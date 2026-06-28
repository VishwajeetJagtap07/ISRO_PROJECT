"""Crop prediction utilities for uploaded data."""

import pandas as pd

from utils.model_loader import (
    get_xgboost_feature_names,
    load_crop_label_encoder,
    load_xgboost_model,
)


def validate_upload_features(df: pd.DataFrame) -> tuple[bool, list[str], list[str]]:
    """
    Validate uploaded CSV against XGBoost required features.
    Returns (is_valid, missing_cols, extra_info).
    """
    required = get_xgboost_feature_names()
    missing = [c for c in required if c not in df.columns]
    return len(missing) == 0, missing, required


def predict_crops(df: pd.DataFrame) -> pd.DataFrame:
    """Run XGBoost inference and attach predicted crop labels."""
    model = load_xgboost_model()
    encoder = load_crop_label_encoder()
    features = get_xgboost_feature_names()

    result = df.copy()
    X = result[features].apply(pd.to_numeric, errors="coerce").fillna(0)
    preds = model.predict(X)
    result["PredictedCrop"] = encoder.inverse_transform(preds.astype(int))

    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(X)
        result["Confidence"] = proba.max(axis=1).round(4)

    return result
