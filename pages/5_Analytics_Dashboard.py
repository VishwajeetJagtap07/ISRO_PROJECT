"""Analytics Dashboard — KRISHI_DRISHTI."""

import plotly.express as px
import streamlit as st

from utils.calculations import crop_distribution_stats, monthly_trend
from utils.charts import render_feature_distribution, render_monthly_trend, render_seaborn_heatmap
from utils.data_loader import get_crop_summary, load_crop_map, load_time_series, load_training_dataset
from utils.styling import apply_page_config, inject_custom_css, plotly_layout_defaults
from utils.ui_components import (
    ICONS,
    kpi_card,
    render_footer,
    render_hero,
    render_status_bar,
    section_header,
    sidebar_controls,
)

apply_page_config("Analytics Dashboard", "📊")
inject_custom_css()
sidebar_controls()
render_status_bar()

render_hero(
    "Analytics Dashboard",
    "Consolidated dataset statistics, spectral correlations, distributions, and temporal trends.",
    ICONS["analytics"],
)

sample_size = st.sidebar.slider("📊 Analysis sample", 2000, 20000, 8000, 1000)
feature_col = st.sidebar.selectbox("🔬 Feature distribution", ["NDVI_mean", "EVI_mean", "NDVI_std", "EVI_std", "VV_mean", "VH_mean"])

with st.spinner("📊 Aggregating mission analytics…"):
    crop_df = load_crop_map(sample_size=sample_size)
    train_df = load_training_dataset(sample_size=sample_size)
    ts_df = load_time_series()
    summary = get_crop_summary()

section_header("Dataset Telemetry", "📡")

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    kpi_card("Map Fields", f"{len(crop_df):,}", "Crop polygons", ICONS["fields"], "blue")
with k2:
    kpi_card("Training Set", f"{len(train_df):,}", "ML samples", ICONS["models"], "purple")
with k3:
    kpi_card("Time Series", f"{len(ts_df):,}", "Observations", ICONS["observations"], "teal")
with k4:
    kpi_card("Features", str(len(train_df.columns)), "Spectral bands", "🔬", "green")
with k5:
    kpi_card("Crop Types", str(crop_df["CropName"].nunique()), "Classified", ICONS["crops"], "amber")

tab_dist, tab_corr, tab_trend, tab_top = st.tabs(["📊 Distributions", "🔗 Correlation", "📅 Trends", "🏆 Top Crops"])

with tab_dist:
    dist = crop_distribution_stats(crop_df)
    fig = px.bar(dist.head(12), x="CropName", y="count", color="count",
                 color_continuous_scale=["#0B1F3A", "#1E88E5", "#4CAF50"])
    layout = plotly_layout_defaults()
    layout["title"] = "Crop Distribution"
    layout["showlegend"] = False
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        fig2 = px.histogram(crop_df, x="NDVI_mean", nbins=40, color_discrete_sequence=["#4CAF50"])
        layout2 = plotly_layout_defaults()
        layout2["title"] = "NDVI Histogram"
        fig2.update_layout(**layout2)
        st.plotly_chart(fig2, use_container_width=True)
    with col_b:
        if feature_col in train_df.columns:
            render_feature_distribution(train_df, feature_col)

with tab_corr:
    numeric_cols = [c for c in ["NDVI_mean", "EVI_mean", "NDVI_std", "EVI_std"] if c in crop_df.columns]
    if len(numeric_cols) >= 2:
        render_seaborn_heatmap(crop_df[numeric_cols].corr(), "Spectral Index Correlations")
        fig3 = px.imshow(train_df[["NDVI_mean", "EVI_mean", "NDVI_max", "EVI_max"]].corr(),
                         text_auto=".2f", color_continuous_scale=["#0B1F3A", "#1E88E5", "#4CAF50"])
        layout3 = plotly_layout_defaults()
        layout3["title"] = "Training Dataset Correlation"
        fig3.update_layout(**layout3)
        st.plotly_chart(fig3, use_container_width=True)

with tab_trend:
    for col in ["NDWI", "NDVI", "EVI"]:
        trend = monthly_trend(ts_df, col)
        if not trend.empty:
            with st.expander(f"📅 Monthly {col} Trend", expanded=(col == "NDWI")):
                fig_t = px.line(trend, x="Month", y=col, markers=True, color_discrete_sequence=["#1E88E5"])
                layout_t = plotly_layout_defaults()
                layout_t["title"] = f"Mean {col} by Month"
                fig_t.update_layout(**layout_t)
                st.plotly_chart(fig_t, use_container_width=True)
                render_monthly_trend(trend, col, f"Seaborn: {col} Seasonal Profile")

with tab_top:
    top = summary.head(15)[["CropName", "field_count", "NDVI_mean", "EVI_mean"]]
    top.columns = ["Crop", "Fields", "Mean NDVI", "Mean EVI"]
    st.dataframe(top.style.background_gradient(subset=["Mean NDVI"], cmap="Greens"), use_container_width=True, hide_index=True)

render_footer()
