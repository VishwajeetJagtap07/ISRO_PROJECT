"""Crop Classification Map — KRISHI_DRISHTI."""

import plotly.express as px
import streamlit as st

from utils.calculations import crop_distribution_stats, crop_statistics_table
from utils.data_loader import get_map_center, get_unique_crops, load_crop_map
from utils.map_generator import create_crop_classification_map, get_crop_legend_items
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

apply_page_config("Crop Classification Map", "🌾")
inject_custom_css()
sidebar_controls()
view = map_view_controls("crop")
render_status_bar(basemap_label=view["basemap_label"])

render_hero(
    "Crop Classification Map",
    "3D crop skyline — extruded columns scaled by NDVI with glowing base markers.",
    ICONS["crops"],
)

all_crops = get_unique_crops()
sample_size = st.sidebar.slider("📍 Sample size", 1000, 20000, 8000, 1000)
search_crop = st.sidebar.text_input("🔍 Search crop", placeholder="Type crop name…")
selected_crops = st.sidebar.multiselect("🌾 Filter crops", all_crops, default=all_crops)

with st.spinner("🛰️ Acquiring crop classification layer…"):
    df = load_crop_map(sample_size=sample_size)
    lat, lon = get_map_center()

if search_crop:
    df = df[df["CropName"].str.contains(search_crop, case=False, na=False)]
if selected_crops:
    df = df[df["CropName"].isin(selected_crops)]

df_display = df.copy()

section_header("Mission Telemetry", "📡")
m1, m2, m3, m4 = st.columns(4)
with m1:
    kpi_card("Fields on Map", f"{len(df_display):,}", "Active markers", ICONS["fields"], "blue")
with m2:
    kpi_card("Crop Classes", str(df_display["CropName"].nunique()), "Distinct types", ICONS["crops"], "green")
with m3:
    kpi_card("Mean NDVI", f"{df_display['NDVI_mean'].mean():.3f}", "Canopy health", ICONS["ndvi"], "teal")
with m4:
    kpi_card("Mean EVI", f"{df_display['EVI_mean'].mean():.2f}", "Enhanced VI", "🔬", "purple")

section_header("3D Crop Skyline Layer", "🗺️")

visible_crops = df_display["CropName"].unique().tolist()
legend = get_crop_legend_items(visible_crops)[:12]

with st.spinner("Rendering 3D geospatial view…"):
    deck = create_crop_classification_map(
        df_display, lat, lon,
        zoom=view["zoom"], pitch=view["pitch"], bearing=view["bearing"],
        basemap=view["basemap"],
    )

render_eo_map(
    deck,
    map_key="crop",
    title="Crop Classification — 3D Skyline",
    subtitle="ColumnLayer + ScatterGlow · NDVI-scaled heights · Multi-theme basemap",
    legend_title="Crop Legend",
    legend_items=legend,
    height=660,
    basemap_label=view["basemap_label"],
)

tab_pie, tab_bar, tab_table = st.tabs(["📊 Distribution", "📈 Top 10", "📋 Statistics"])
crop_counts = crop_distribution_stats(df_display)

with tab_pie:
    fig_pie = px.pie(crop_counts, names="CropName", values="count", hole=0.45,
                     color_discrete_sequence=px.colors.qualitative.Set2)
    layout = plotly_layout_defaults()
    layout["title"] = "Crop Distribution"
    fig_pie.update_layout(**layout)
    st.plotly_chart(fig_pie, use_container_width=True)

with tab_bar:
    fig_bar = px.bar(crop_counts.head(10), x="CropName", y="count", color="count",
                     color_continuous_scale=["#0B1F3A", "#1E88E5", "#4CAF50"])
    layout2 = plotly_layout_defaults()
    layout2["title"] = "Top 10 Crops"
    layout2["showlegend"] = False
    fig_bar.update_layout(**layout2)
    st.plotly_chart(fig_bar, use_container_width=True)

with tab_table:
    st.dataframe(crop_statistics_table(df_display), use_container_width=True, hide_index=True)

render_footer()
