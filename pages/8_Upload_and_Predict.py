"""Upload & Predict — KRISHI_DRISHTI."""

import io

import pandas as pd
import plotly.express as px
import streamlit as st

from utils.data_loader import load_training_dataset
from utils.map_generator import create_prediction_map, get_crop_legend_items
from utils.model_loader import get_xgboost_feature_names
from utils.predictions import predict_crops, validate_upload_features
from utils.styling import apply_page_config, inject_custom_css, plotly_layout_defaults
from utils.ui_components import (
    ICONS,
    kpi_card,
    map_view_controls,
    render_eo_map,
    render_footer,
    render_hero,
    render_status_bar,
    section_header,
    sidebar_controls,
)

apply_page_config("Upload & Predict", "📤")
inject_custom_css()
sidebar_controls()
view = map_view_controls("predict")
render_status_bar(basemap_label=view["basemap_label"])

render_hero(
    "Upload & Predict",
    "Run XGBoost crop inference — confidence-scaled 3D towers on satellite basemap.",
    ICONS["upload"],
)

required_features = get_xgboost_feature_names()

with st.expander(f"🔬 Required features ({len(required_features)})"):
    st.code(", ".join(required_features))

uploaded = st.file_uploader("📂 Upload CSV file", type=["csv"])

if uploaded is not None:
    with st.spinner("📡 Ingesting telemetry…"):
        input_df = pd.read_csv(uploaded)

    st.success(f"✅ Loaded {len(input_df):,} rows")
    is_valid, missing, _ = validate_upload_features(input_df)

    if not is_valid:
        st.error(f"❌ Missing {len(missing)} features: {missing[:10]}…")
    else:
        if st.button("🚀 Run Inference", type="primary"):
            with st.spinner("🧠 Running XGBoost model…"):
                st.session_state["predictions"] = predict_crops(input_df)

    if "predictions" in st.session_state:
        results = st.session_state["predictions"]

        section_header("Inference Telemetry", "📡")
        p1, p2, p3 = st.columns(3)
        with p1:
            kpi_card("Predictions", f"{len(results):,}", "Fields classified", ICONS["fields"], "blue")
        with p2:
            kpi_card("Crop Types", str(results["PredictedCrop"].nunique()), "Output classes", ICONS["crops"], "green")
        with p3:
            if "Confidence" in results.columns:
                kpi_card("Confidence", f"{results['Confidence'].mean():.1%}", "Mean probability", ICONS["confidence"], "teal", "up")

        tab_map, tab_chart, tab_data = st.tabs(["🗺️ 3D Map", "📊 Distribution", "📋 Data"])

        with tab_map:
            if "Latitude" in results.columns and "Longitude" in results.columns:
                lat = float(results["Latitude"].mean())
                lon = float(results["Longitude"].mean())
                legend = get_crop_legend_items(results["PredictedCrop"].unique().tolist())[:12]
                with st.spinner("Rendering prediction map…"):
                    deck = create_prediction_map(
                        results, lat, lon,
                        zoom=view["zoom"], pitch=view["pitch"], bearing=view["bearing"],
                        basemap=view["basemap"],
                    )
                render_eo_map(
                    deck,
                    map_key="predict",
                    title="ML Prediction Towers",
                    subtitle="ColumnLayer + Glow · Confidence-scaled heights · Multi-theme basemap",
                    legend_title="Predicted Crops",
                    legend_items=legend,
                    height=660,
                    basemap_label=view["basemap_label"],
                )
            else:
                st.warning("Include **Latitude** and **Longitude** for map display.")

        with tab_chart:
            counts = results["PredictedCrop"].value_counts().reset_index()
            counts.columns = ["Crop", "Count"]
            fig = px.pie(counts, names="Crop", values="Count", hole=0.4,
                         color_discrete_sequence=px.colors.qualitative.Set2)
            layout = plotly_layout_defaults()
            layout["title"] = "Predicted Distribution"
            fig.update_layout(**layout)
            st.plotly_chart(fig, use_container_width=True)

        with tab_data:
            st.dataframe(results.head(200), use_container_width=True)

        buf = io.StringIO()
        results.to_csv(buf, index=False)
        st.download_button("⬇️ Download CSV", buf.getvalue(), "agritwin_predictions.csv", "text/csv")

else:
    st.info("Upload CSV or run demo below.")
    if st.button("🧪 Demo: 100 training rows"):
        with st.spinner("Running demo…"):
            st.session_state["predictions"] = predict_crops(load_training_dataset(sample_size=100))
        st.rerun()

render_footer()
