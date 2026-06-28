"""Drought Monitoring — KRISHI_DRISHTI."""

import plotly.express as px
import streamlit as st

from utils.calculations import aggregate_by_crop, classify_drought, compute_ndvi_mean
from utils.data_loader import get_map_center, load_crop_map
from utils.map_generator import DROUGHT_LEGEND, create_drought_map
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

apply_page_config("Drought Monitoring", "🏜️")
inject_custom_css()
sidebar_controls()
view = map_view_controls("drought")
render_status_bar(basemap_label=view["basemap_label"])

render_hero(
    "Drought Monitoring",
    "3D grid-cell drought map from NDVI — visually distinct square cells with severity overlay.",
    ICONS["drought"],
)

sample_size = st.sidebar.slider("📍 Sample size", 1000, 20000, 8000, 1000)

with st.spinner("🏜️ Analysing NDVI drought signatures…"):
    df = load_crop_map(sample_size=sample_size)
    lat, lon = get_map_center()
    df = df.copy()
    df["NDVI_mean_computed"] = compute_ndvi_mean(df)
    if "NDVI_mean" in df.columns:
        df["NDVI_mean"] = df["NDVI_mean"].fillna(df["NDVI_mean_computed"])
    else:
        df["NDVI_mean"] = df["NDVI_mean_computed"]
    df["drought_category"] = classify_drought(df["NDVI_mean"].fillna(0))

section_header("Mission Telemetry", "📡")
severe = (df["drought_category"] == "Severe").sum()
moderate = (df["drought_category"] == "Moderate").sum()
normal = (df["drought_category"] == "Normal").sum()

d1, d2, d3, d4 = st.columns(4)
with d1:
    kpi_card("Mean NDVI", f"{df['NDVI_mean'].mean():.3f}", "Vegetation index", ICONS["ndvi"], "green")
with d2:
    kpi_card("Severe", f"{severe:,}", f"{100*severe/len(df):.1f}%", ICONS["priority"], "amber", "down")
with d3:
    kpi_card("Moderate", f"{moderate:,}", "Watch list", "⚡", "blue")
with d4:
    kpi_card("Normal", f"{normal:,}", "Healthy canopy", "✅", "teal", "up")

section_header("3D Grid Drought Layer", "🗺️")

with st.spinner("Rendering drought extrusion layer…"):
    deck = create_drought_map(
        df, lat, lon, view["zoom"], view["pitch"], view["bearing"], view["basemap"],
    )

render_eo_map(
    deck,
    map_key="drought",
    title="NDVI Drought Monitor — Grid Cells",
    subtitle="GridLayer + Severity Scatter · Square cells · Lower NDVI = taller/red",
    legend_title="Drought Scale",
    legend_items=DROUGHT_LEGEND,
    height=660,
    basemap_label=view["basemap_label"],
)

tab_tree, tab_dist, tab_hist = st.tabs(["🌳 Treemap", "📊 Distribution", "📈 Histogram"])

with tab_tree:
    crop_drought = aggregate_by_crop(df, "NDVI_mean")
    fig = px.treemap(crop_drought, path=["CropName"], values="field_count",
                     color="NDVI_mean_mean", color_continuous_scale=["#E53935", "#FFB74D", "#4CAF50"])
    layout = plotly_layout_defaults()
    layout["title"] = "Drought by Crop"
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True)

with tab_dist:
    cat_counts = df["drought_category"].value_counts().reset_index()
    cat_counts.columns = ["Category", "Count"]
    fig2 = px.bar(cat_counts, x="Category", y="Count", color="Category",
                  color_discrete_map={"Severe": "#E53935", "Moderate": "#FF9800", "Normal": "#4CAF50"})
    layout2 = plotly_layout_defaults()
    layout2["title"] = "Category Distribution"
    layout2["showlegend"] = False
    fig2.update_layout(**layout2)
    st.plotly_chart(fig2, use_container_width=True)

with tab_hist:
    fig3 = px.histogram(df, x="NDVI_mean", color="drought_category", nbins=40,
                        color_discrete_map={"Severe": "#E53935", "Moderate": "#FF9800", "Normal": "#4CAF50"})
    layout3 = plotly_layout_defaults()
    layout3["title"] = "NDVI Distribution"
    fig3.update_layout(**layout3)
    st.plotly_chart(fig3, use_container_width=True)

render_footer()
