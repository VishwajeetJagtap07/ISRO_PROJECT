"""Crop Health Monitoring — KRISHI_DRISHTI."""

import plotly.express as px
import streamlit as st

from utils.calculations import aggregate_by_crop, classify_health, compute_health_score
from utils.data_loader import get_map_center, load_crop_map
from utils.map_generator import HEALTH_LEGEND, create_health_map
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

apply_page_config("Crop Health Monitoring", "🌿")
inject_custom_css()
sidebar_controls()
view = map_view_controls("health")
render_status_bar(basemap_label=view["basemap_label"])

render_hero(
    "Crop Health Monitoring",
    "Health cityscape — 3D columns scaled by HealthScore on smooth heatmap carpet.",
    ICONS["health"],
)

sample_size = st.sidebar.slider("📍 Sample size", 1000, 20000, 8000, 1000)

with st.spinner("🌿 Computing vegetation health scores…"):
    df = load_crop_map(sample_size=sample_size)
    lat, lon = get_map_center()
    df = df.copy()
    df["HealthScore"] = compute_health_score(df)
    df["health_category"] = classify_health(df["HealthScore"])

section_header("Mission Telemetry", "📡")
healthy = (df["health_category"] == "Healthy").sum()
moderate = (df["health_category"] == "Moderate").sum()
poor = (df["health_category"] == "Poor").sum()

h1, h2, h3, h4 = st.columns(4)
with h1:
    kpi_card("Mean Score", f"{df['HealthScore'].mean():.3f}", "Composite index", ICONS["health"], "green")
with h2:
    kpi_card("Healthy", f"{healthy:,}", f"{100*healthy/len(df):.1f}%", "✅", "teal", "up")
with h3:
    kpi_card("Moderate", f"{moderate:,}", "Watch zones", "⚡", "blue")
with h4:
    kpi_card("Poor", f"{poor:,}", "Intervention", ICONS["priority"], "amber", "down")

section_header("3D Health Cityscape", "🗺️")

with st.spinner("Rendering health geospatial layer…"):
    deck = create_health_map(
        df, lat, lon, view["zoom"], view["pitch"], view["bearing"], view["basemap"],
    )

render_eo_map(
    deck,
    map_key="health",
    title="Vegetation Health Cityscape",
    subtitle="ColumnLayer + HeatmapLayer · Height = HealthScore · Poor→Healthy ramp",
    legend_title="Health Scale",
    legend_items=HEALTH_LEGEND,
    height=660,
    basemap_label=view["basemap_label"],
)

tab_hist, tab_corr, tab_crop = st.tabs(["📈 Histogram", "🔗 Correlation", "🌾 By Crop"])

with tab_hist:
    fig = px.histogram(df, x="HealthScore", color="health_category", nbins=40,
                       color_discrete_map={"Poor": "#E53935", "Moderate": "#FFB74D", "Healthy": "#4CAF50"})
    layout = plotly_layout_defaults()
    layout["title"] = "Health Score Distribution"
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True)

with tab_corr:
    sample = df.sample(min(3000, len(df)), random_state=42)
    fig2 = px.scatter(sample, x="NDVI_mean", y="EVI_mean", color="HealthScore",
                      color_continuous_scale=["#E53935", "#FFB74D", "#4CAF50"], opacity=0.65, trendline="ols")
    layout2 = plotly_layout_defaults()
    layout2["title"] = "NDVI vs EVI"
    fig2.update_layout(**layout2)
    st.plotly_chart(fig2, use_container_width=True)

with tab_crop:
    crop_health = aggregate_by_crop(df, "HealthScore")
    fig3 = px.bar(crop_health.sort_values("HealthScore_mean", ascending=False).head(12),
                  x="CropName", y="HealthScore_mean", error_y="HealthScore_std",
                  color="HealthScore_mean", color_continuous_scale=["#E53935", "#FFB74D", "#4CAF50"])
    layout3 = plotly_layout_defaults()
    layout3["title"] = "Mean Health by Crop"
    layout3["showlegend"] = False
    fig3.update_layout(**layout3)
    st.plotly_chart(fig3, use_container_width=True)

render_footer()
