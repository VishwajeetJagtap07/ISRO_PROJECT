"""Cached ML model loading for KRISHI_DRISHTI."""

from pathlib import Path

import joblib
import streamlit as st

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"

MODEL_FILES = {
    "xgboost_crop": "xgboost_crop_model.pkl",
    "random_forest_crop": "random_forest_crop_model.pkl",
    "category_model": "category_model.pkl",
    "crop_label_encoder": "crop_label_encoder.pkl",
    "category_encoder": "category_encoder.pkl",
    "feature_columns": "feature_columns.pkl",
}


@st.cache_resource(show_spinner="Loading ML models…")
def load_xgboost_model():
    return joblib.load(MODELS_DIR / MODEL_FILES["xgboost_crop"])


@st.cache_resource(show_spinner="Loading Random Forest model…")
def load_random_forest_model():
    return joblib.load(MODELS_DIR / MODEL_FILES["random_forest_crop"])


@st.cache_resource(show_spinner="Loading category model…")
def load_category_model():
    return joblib.load(MODELS_DIR / MODEL_FILES["category_model"])


@st.cache_resource
def load_crop_label_encoder():
    return joblib.load(MODELS_DIR / MODEL_FILES["crop_label_encoder"])


@st.cache_resource
def load_category_encoder():
    return joblib.load(MODELS_DIR / MODEL_FILES["category_encoder"])


@st.cache_resource
def load_feature_columns() -> list[str]:
    return joblib.load(MODELS_DIR / MODEL_FILES["feature_columns"])


def get_xgboost_feature_names() -> list[str]:
    """Return feature names required by the XGBoost crop model."""
    model = load_xgboost_model()
    return list(model.feature_names_in_)


def get_model_count() -> int:
    return len(MODEL_FILES)
