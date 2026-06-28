"""Data loading utilities with caching for KRISHI_DRISHTI."""

from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@st.cache_data(show_spinner="Loading crop classification data…")
def load_crop_map(sample_size: int | None = None) -> pd.DataFrame:
    """Load predicted crop map with optional sampling for map performance."""
    path = DATA_DIR / "predicted_crop_map.csv"
    df = pd.read_csv(path)
    if sample_size and len(df) > sample_size:
        df = df.sample(n=sample_size, random_state=42).reset_index(drop=True)
    return df


@st.cache_data(show_spinner="Loading time series data…")
def load_time_series(crop_filter: str | None = None) -> pd.DataFrame:
    """Load merged time series; optionally filter by crop."""
    path = DATA_DIR / "time_series_merged.csv"
    df = pd.read_csv(path)
    if crop_filter and crop_filter != "All":
        df = df[df["CropName"] == crop_filter]
    return df


@st.cache_data(show_spinner="Loading training dataset…")
def load_training_dataset(sample_size: int | None = None) -> pd.DataFrame:
    """Load full training dataset with optional sampling."""
    path = DATA_DIR / "training_dataset_final.csv"
    df = pd.read_csv(path)
    if sample_size and len(df) > sample_size:
        df = df.sample(n=sample_size, random_state=42).reset_index(drop=True)
    return df


@st.cache_data
def get_platform_stats() -> dict:
    """Return platform-wide KPI statistics."""
    crop_path = DATA_DIR / "predicted_crop_map.csv"
    ts_path = DATA_DIR / "time_series_merged.csv"
    crop_df = pd.read_csv(crop_path, usecols=["CropName"])
    ts_rows = sum(1 for _ in open(ts_path, encoding="utf-8")) - 1
    return {
        "total_fields": len(crop_df),
        "total_crop_types": int(crop_df["CropName"].nunique()),
        "total_observations": ts_rows,
        "num_models": 6,
    }


@st.cache_data
def get_crop_summary() -> pd.DataFrame:
    """Aggregate field counts and mean indices by crop type."""
    df = load_crop_map()
    ndwi_cols = [c for c in df.columns if "NDWI" in c]
    agg: dict = {"FieldID": "count", "NDVI_mean": "mean", "EVI_mean": "mean"}
    for col in ndwi_cols:
        agg[col] = "mean"
    summary = df.groupby("CropName").agg(agg).reset_index()
    summary.rename(columns={"FieldID": "field_count"}, inplace=True)
    return summary.sort_values("field_count", ascending=False)


@st.cache_data
def get_unique_crops() -> list[str]:
    """Return sorted list of crop names."""
    df = load_crop_map()
    return sorted(df["CropName"].dropna().unique().tolist())


@st.cache_data
def get_map_center() -> tuple[float, float]:
    """Compute geographic center of study area."""
    df = load_crop_map(sample_size=5000)
    return float(df["Latitude"].mean()), float(df["Longitude"].mean())
