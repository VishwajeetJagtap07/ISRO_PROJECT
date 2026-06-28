"""Agricultural index calculations for KRISHI_DRISHTI."""

import numpy as np
import pandas as pd


def get_ndwi_columns(df: pd.DataFrame) -> list[str]:
    """Return all columns containing 'NDWI'."""
    return [c for c in df.columns if "NDWI" in c]


def get_ndvi_columns(df: pd.DataFrame) -> list[str]:
    """Return all columns containing 'NDVI'."""
    return [c for c in df.columns if "NDVI" in c]


def compute_ndwi_mean(df: pd.DataFrame) -> pd.Series:
    """Mean of all NDWI columns (zeros treated as missing)."""
    cols = get_ndwi_columns(df)
    if not cols:
        return pd.Series(np.nan, index=df.index)
    return df[cols].replace(0, np.nan).mean(axis=1)


def classify_water_stress(ndwi_mean: pd.Series) -> pd.Series:
    """
    NDWI_mean < 0.1       → High Stress
    0.1 <= NDWI_mean < 0.3 → Medium Stress
    NDWI_mean >= 0.3      → Low Stress
    """
    conditions = [
        ndwi_mean < 0.1,
        (ndwi_mean >= 0.1) & (ndwi_mean < 0.3),
        ndwi_mean >= 0.3,
    ]
    choices = ["High Stress", "Medium Stress", "Low Stress"]
    return pd.Series(np.select(conditions, choices, default="High Stress"), index=ndwi_mean.index)


def compute_ndvi_mean(df: pd.DataFrame) -> pd.Series:
    """Mean of all NDVI columns; falls back to NDVI_mean column."""
    cols = get_ndvi_columns(df)
    if not cols:
        return pd.Series(np.nan, index=df.index)
    if len(cols) == 1 and cols[0] == "NDVI_mean":
        return df["NDVI_mean"]
    return df[cols].replace(0, np.nan).mean(axis=1)


def classify_drought(ndvi_mean: pd.Series) -> pd.Series:
    """
    NDVI_mean < 0.2       → Severe
    0.2 <= NDVI_mean < 0.4 → Moderate
    NDVI_mean >= 0.4      → Normal
    """
    conditions = [
        ndvi_mean < 0.2,
        (ndvi_mean >= 0.2) & (ndvi_mean < 0.4),
        ndvi_mean >= 0.4,
    ]
    choices = ["Severe", "Moderate", "Normal"]
    return pd.Series(np.select(conditions, choices, default="Severe"), index=ndvi_mean.index)


def compute_health_score(df: pd.DataFrame) -> pd.Series:
    """HealthScore = 0.6 × NDVI_mean + 0.4 × EVI_mean (EVI scaled to 0–1)."""
    ndvi = df["NDVI_mean"].fillna(0) if "NDVI_mean" in df.columns else compute_ndvi_mean(df).fillna(0)
    evi = df["EVI_mean"].fillna(0) if "EVI_mean" in df.columns else pd.Series(0.0, index=df.index)
    evi_scaled = (evi - evi.min()) / (evi.max() - evi.min() + 1e-9)
    return (0.6 * ndvi + 0.4 * evi_scaled).clip(0, 1)


def classify_health(health_score: pd.Series) -> pd.Series:
    """Classify health into Poor / Moderate / Healthy using score tertiles."""
    q33 = health_score.quantile(0.33)
    q66 = health_score.quantile(0.66)
    conditions = [
        health_score < q33,
        (health_score >= q33) & (health_score < q66),
        health_score >= q66,
    ]
    choices = ["Poor", "Moderate", "Healthy"]
    return pd.Series(np.select(conditions, choices, default="Moderate"), index=health_score.index)


def aggregate_by_crop(df: pd.DataFrame, value_col: str) -> pd.DataFrame:
    """Mean aggregation grouped by crop."""
    return (
        df.groupby("CropName")[value_col]
        .agg(["mean", "std", "count"])
        .reset_index()
        .rename(columns={"mean": f"{value_col}_mean", "count": "field_count"})
    )


def compute_irrigation_priority(df: pd.DataFrame) -> pd.DataFrame:
    """Priority score from crop water demand weight + water stress."""
    result = df.copy()
    if "NDWI_mean" not in result.columns:
        result["NDWI_mean"] = compute_ndwi_mean(result)
    result["stress_rank"] = (-result["NDWI_mean"]).rank(pct=True)

    high_water_crops = {"Paddy", "Sugarcane", "Maize", "Maize-H", "Tur (Arhar)(Red Gram)", "Moong (Green gram)"}
    result["crop_weight"] = result["CropName"].apply(
        lambda c: 1.0 if c in high_water_crops else (0.7 if c not in ("Fallow", "NA Land") else 0.3)
    )
    result["priority_score"] = (0.5 * result["stress_rank"] + 0.5 * result["crop_weight"]).round(4)
    result["priority_zone"] = pd.cut(
        result["priority_score"],
        bins=[-np.inf, 0.4, 0.7, np.inf],
        labels=["Low", "Medium", "High"],
    )
    return result


def compute_canal_allocation(priority_df: pd.DataFrame, total_water: float) -> pd.DataFrame:
    """Proportional water allocation by crop for priority fields."""
    high = priority_df[priority_df["priority_zone"] == "High"]
    if high.empty:
        return pd.DataFrame(columns=["CropName", "fields", "allocated_mcft"])
    alloc = high.groupby("CropName").size().reset_index(name="fields")
    alloc["weight"] = alloc["fields"] / alloc["fields"].sum()
    alloc["allocated_mcft"] = (alloc["weight"] * total_water).round(2)
    return alloc.sort_values("allocated_mcft", ascending=False)


def monthly_trend(ts_df: pd.DataFrame, value_col: str) -> pd.DataFrame:
    """Mean value by month from time series."""
    if "Month" not in ts_df.columns or value_col not in ts_df.columns:
        return pd.DataFrame()
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    trend = ts_df.groupby("Month")[value_col].mean().reset_index()
    trend["Month"] = pd.Categorical(trend["Month"], categories=month_order, ordered=True)
    return trend.sort_values("Month")


def crop_distribution_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Field count and percentage by crop."""
    counts = df["CropName"].value_counts().reset_index()
    counts.columns = ["CropName", "count"]
    counts["percentage"] = (100 * counts["count"] / counts["count"].sum()).round(2)
    return counts


def crop_statistics_table(df: pd.DataFrame) -> pd.DataFrame:
    """Summary statistics per crop."""
    numeric = [c for c in ["NDVI_mean", "EVI_mean", "NDWI_mean"] if c in df.columns]
    if not numeric:
        numeric = df.select_dtypes(include=[np.number]).columns.tolist()[:3]
    agg_exprs = {c: ["mean", "std", "min", "max"] for c in numeric}
    if "FieldID" in df.columns:
        agg_exprs["FieldID"] = "count"
    stats = df.groupby("CropName").agg(agg_exprs)
    stats.columns = ["_".join(col).strip("_") for col in stats.columns]
    return stats.reset_index().sort_values(
        by=stats.columns[-1] if len(stats.columns) > 1 else "CropName", ascending=False
    )
