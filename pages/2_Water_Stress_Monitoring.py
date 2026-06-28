"""Water Stress Monitoring — KRISHI_DRISHTI."""

import plotly.express as px
import streamlit as st

from utils.calculations import aggregate_by_crop, classify_water_stress, compute_ndwi_mean
from utils.data_loader import get_map_center, load_crop_map
from utils.map_generator import STRESS_LEGEND, create_water_stress_map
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

apply_page_config("Water Stress Monitoring", "💧")
inject_custom_css()
sidebar_controls()
view = map_view_controls("water")
render_status_bar(basemap_label=view["basemap_label"])

render_hero(
    "Water Stress Monitoring",
    "Dual-layer heatmap carpet + 3D hexagon peaks with critical zone pulse markers.",
    ICONS["ndwi"],
)

sample_size = st.sidebar.slider("📍 Sample size", 1000, 20000, 8000, 1000)

with st.spinner("💧 Processing NDWI stress indices…"):
    df = load_crop_map(sample_size=sample_size)
    lat, lon = get_map_center()
    df = df.copy()
    df["NDWI_mean"] = compute_ndwi_mean(df)
    df["stress_category"] = classify_water_stress(df["NDWI_mean"].fillna(-1))

section_header("Mission Telemetry", "📡")
high = (df["stress_category"] == "High Stress").sum()
medium = (df["stress_category"] == "Medium Stress").sum()
low = (df["stress_category"] == "Low Stress").sum()

s1, s2, s3, s4 = st.columns(4)
with s1:
    kpi_card("Mean NDWI", f"{df['NDWI_mean'].mean():.3f}", "Water index", ICONS["ndwi"], "teal")
with s2:
    kpi_card("High Stress", f"{high:,}", f"{100*high/len(df):.1f}%", ICONS["priority"], "amber", "down")
with s3:
    kpi_card("Medium", f"{medium:,}", "Watch zones", "⚡", "blue")
with s4:
    kpi_card("Low Stress", f"{low:,}", "Healthy moisture", "✅", "green", "up")

section_header("Heatmap + 3D Hexagon Peaks", "🗺️")

with st.spinner("Rendering extruded hexagon layer…"):
    deck = create_water_stress_map(
        df, lat, lon, view["zoom"], view["pitch"], view["bearing"], view["basemap"],
    )

render_eo_map(
    deck,
    map_key="water",
    title="NDWI Water Stress — Dual Layer",
    subtitle="HeatmapLayer + HexagonLayer + Critical Pulse · 6-color ramp",
    legend_title="Stress Scale",
    legend_items=STRESS_LEGEND,
    height=660,
    basemap_label=view["basemap_label"],
)

tab_pie, tab_crop = st.tabs(["📊 Distribution", "🌾 By Crop"])

with tab_pie:
    level_counts = df["stress_category"].value_counts().reset_index()
    level_counts.columns = ["Category", "Count"]
    fig = px.pie(level_counts, names="Category", values="Count", hole=0.4,
                 color_discrete_map={"High Stress": "#E53935", "Medium Stress": "#FFB74D", "Low Stress": "#4CAF50"})
    layout = plotly_layout_defaults()
    layout["title"] = "Stress Distribution"
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True)

with tab_crop:
    crop_stress = aggregate_by_crop(df, "NDWI_mean")
    fig2 = px.bar(crop_stress.sort_values("NDWI_mean_mean"), x="NDWI_mean_mean", y="CropName",
                  orientation="h", color="NDWI_mean_mean",
                  color_continuous_scale=["#E53935", "#FFB74D", "#4CAF50"])
    layout2 = plotly_layout_defaults()
    layout2["title"] = "Mean NDWI by Crop"
    layout2["showlegend"] = False
    fig2.update_layout(**layout2)
    st.plotly_chart(fig2, use_container_width=True)

render_footer()
