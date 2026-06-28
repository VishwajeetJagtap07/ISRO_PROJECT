"""Canal Management Prototype — KRISHI_DRISHTI."""

import plotly.express as px
import streamlit as st

from utils.calculations import compute_canal_allocation, compute_irrigation_priority, compute_ndwi_mean
from utils.data_loader import get_map_center, load_crop_map
from utils.map_generator import CANAL_LEGEND, create_canal_map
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

apply_page_config("Canal Management Prototype", "🚰")
inject_custom_css()
sidebar_controls()
view = map_view_controls("canal")
render_status_bar(basemap_label=view["basemap_label"])

render_hero(
    "Canal Management Prototype",
    "3D priority towers with arc connections between high-priority clusters — data-driven irrigation intelligence.",
    ICONS["canal"],
)

sample_size = st.sidebar.slider("📍 Sample size", 1000, 20000, 8000, 1000)
water_allocation = st.sidebar.number_input("💦 Water budget (MCFT)", 50, 500, 150, 10)

with st.spinner("🚰 Computing irrigation priority matrix…"):
    df = load_crop_map(sample_size=sample_size)
    lat, lon = get_map_center()
    df = df.copy()
    df["NDWI_mean"] = compute_ndwi_mean(df)
    df = compute_irrigation_priority(df)

high_count = (df["priority_zone"] == "High").sum()

section_header("Mission Telemetry", "📡")
c1, c2, c3, c4 = st.columns(4)
with c1:
    kpi_card("High Priority", f"{high_count:,}", "Immediate action", ICONS["priority"], "amber", "down")
with c2:
    kpi_card("Medium", f"{(df['priority_zone'] == 'Medium').sum():,}", "Scheduled", "⚡", "blue")
with c3:
    kpi_card("Low Priority", f"{(df['priority_zone'] == 'Low').sum():,}", "Standard", "✅", "teal")
with c4:
    kpi_card("Water Budget", f"{water_allocation}", "MCFT allocated", ICONS["water"], "green")

section_header("3D Priority Towers + Arcs", "🗺️")

with st.spinner("Rendering canal priority layer…"):
    deck = create_canal_map(
        df, lat, lon, view["zoom"], view["pitch"], view["bearing"], view["basemap"],
    )

render_eo_map(
    deck,
    map_key="canal",
    title="Irrigation Priority Towers",
    subtitle="ColumnLayer + ArcLayer · Height = priority · Arc connections between clusters",
    legend_title="Priority Scale",
    legend_items=CANAL_LEGEND,
    height=660,
    basemap_label=view["basemap_label"],
)

section_header("Water Allocation Matrix", "💦")
alloc = compute_canal_allocation(df, water_allocation)
if not alloc.empty:
    st.dataframe(alloc, use_container_width=True, hide_index=True)
    fig = px.bar(alloc, x="CropName", y="allocated_mcft", color="allocated_mcft",
                 color_continuous_scale=["#0B1F3A", "#1E88E5", "#4CAF50"])
    layout = plotly_layout_defaults()
    layout["title"] = f"Allocation ({water_allocation} MCFT)"
    layout["showlegend"] = False
    fig.update_layout(**layout)
    st.plotly_chart(fig, use_container_width=True)

st.info("**Future:** Canal GIS layers · Rainfall forecasting · Real-time satellite monitoring")
render_footer()
