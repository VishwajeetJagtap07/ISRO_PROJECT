"""Model Information — KRISHI_DRISHTI."""

import streamlit as st

from utils.data_loader import load_training_dataset
from utils.model_loader import (
    get_xgboost_feature_names,
    load_category_encoder,
    load_crop_label_encoder,
    load_feature_columns,
    load_random_forest_model,
    load_xgboost_model,
)
from utils.styling import apply_page_config, inject_custom_css
from utils.ui_components import (
    ICONS,
    kpi_card,
    render_footer,
    render_hero,
    render_model_pipeline,
    render_status_bar,
    section_header,
    sidebar_controls,
)

apply_page_config("Model Information", "🛰️")
inject_custom_css()
sidebar_controls()
render_status_bar()

render_hero(
    "Model Information",
    "Technical documentation for the KRISHI_DRISHTI hierarchical satellite classification pipeline.",
    ICONS["satellite"],
)

with st.spinner("🧠 Loading model registry…"):
    xgb = load_xgboost_model()
    rf = load_random_forest_model()
    crop_encoder = load_crop_label_encoder()
    cat_encoder = load_category_encoder()
    all_features = load_feature_columns()
    xgb_features = get_xgboost_feature_names()
    train_df = load_training_dataset(sample_size=5000)

section_header("Inference Pipeline", "⚙️")
render_model_pipeline()

section_header("Model Registry", "📡")

m1, m2, m3, m4 = st.columns(4)
with m1:
    kpi_card("Crop Classes", str(len(crop_encoder.classes_)), "Output labels", ICONS["crops"], "green")
with m2:
    kpi_card("Categories", str(len(cat_encoder.classes_)), "Hierarchy level", "🔀", "blue")
with m3:
    kpi_card("Total Features", str(len(all_features)), "Engineered indices", "🔬", "teal")
with m4:
    kpi_card("XGBoost Features", str(len(xgb_features)), "Selected subset", ICONS["models"], "purple")

tab_models, tab_features, tab_accuracy = st.tabs(["🧠 Models", "🔬 Features", "📈 Accuracy"])

with tab_models:
    st.markdown(
        """
        <div class="agri-card fade-in-up">
            <h3>Hierarchical Classification Architecture</h3>
            <p class="value" style="font-size:0.92rem;font-weight:400;color:#94A3B8;line-height:1.8;">
            <b>Stage 1 — Category Model (XGBoost):</b> 6 agronomic categories<br>
            <b>Stage 2 — Random Forest:</b> 80-feature fine-grained classification<br>
            <b>Stage 3 — XGBoost:</b> 30-feature optimized deployment inference
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**🌾 Crop Labels**")
        st.write(list(crop_encoder.classes_))
    with col2:
        st.markdown("**🔀 Category Labels**")
        st.write(list(cat_encoder.classes_))

with tab_features:
    sar = [f for f in all_features if "_VV" in f or "_VH" in f]
    optical = [f for f in all_features if any(x in f for x in ["NDVI", "EVI", "GNDVI", "SAVI", "NDWI", "NDMI", "RENDVI"])]
    agg = [f for f in all_features if any(x in f for x in ["_max", "_min", "_mean", "_std", "_range"])]
    for label, feats in [("SAR Features", sar), ("Optical Indices", optical), ("Aggregated Stats", agg), ("XGBoost Selected", xgb_features)]:
        with st.expander(f"🔬 {label} — {len(feats)}"):
            st.write(", ".join(feats))

with tab_accuracy:
    st.markdown(
        """
        <div class="agri-card fade-in-up">
            <h3>Validation Summary</h3>
            <p class="value" style="font-size:0.92rem;font-weight:400;color:#94A3B8;line-height:1.8;">
            Trained on <b>July–December</b> multi-temporal observations with stratified cross-validation.
            Hierarchical approach improves rare-class discrimination vs flat classification.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if "Category" in train_df.columns:
        st.bar_chart(train_df["Category"].value_counts())

st.warning(
    "⚠️ Prototype trained on **July–December observations only**. "
    "Accuracy expected to improve with additional seasonal data."
)

render_footer()
