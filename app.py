"""KRISHI_DRISHTI — Home page."""

import plotly.express as px
import streamlit as st

from utils.data_loader import get_crop_summary, get_platform_stats
from utils.styling import apply_page_config, inject_custom_css, plotly_layout_defaults
from utils.ui_components import (
    ICONS,
    kpi_card,
    render_architecture_diagram,
    render_footer,
    render_hero,
    render_module_cards,
    render_status_bar,
    section_header,
    sidebar_controls,
)

apply_page_config("Home", "🛰️")
inject_custom_css()
sidebar_controls()
render_status_bar()

render_hero(
    title="KRISHI_DRISHTI",
    subtitle=(
        "A practical satellite intelligence system for field monitoring and crop insights using "
        "real geographic coordinates and simple, easy-to-read maps. Track crop classification, "
        "water stress, drought risk, crop health, and canal planning across Karnataka."
    ),
    icon=ICONS["satellite"],
    badges=["KRISHI_DRISHTI", "EARTH OBSERVATION", "AI + FIELD INSIGHTS"],
)

with st.spinner("🛰️ Acquiring platform telemetry…"):
    stats = get_platform_stats()
    summary = get_crop_summary()

section_header("Mission KPIs", "📡")

c1, c2, c3, c4 = st.columns(4)
with c1:
    kpi_card("Total Fields", f"{stats['total_fields']:,}", "Field polygons mapped", ICONS["fields"], "blue", "up")
with c2:
    kpi_card("Crop Types", str(stats["total_crop_types"]), "Distinct classifications", ICONS["crops"], "green", "neutral")
with c3:
    kpi_card("Observations", f"{stats['total_observations']:,}", "Time-series records", ICONS["observations"], "teal", "up")
with c4:
    kpi_card("ML Models", str(stats["num_models"]), "Pipeline artifacts", ICONS["models"], "purple", "neutral")

section_header("Crop Distribution Overview", "🌾")

fig = px.pie(
    summary[["CropName", "field_count"]],
    names="CropName",
    values="field_count",
    hole=0.5,
    color_discrete_sequence=px.colors.sequential.Tealgrn,
)
layout = plotly_layout_defaults()
layout["title"] = dict(text="Regional Crop Composition", font=dict(size=14))
fig.update_layout(**layout)
fig.update_traces(textposition="outside", textinfo="percent+label")
st.plotly_chart(fig, use_container_width=True)

section_header("System Architecture", "⚙️")
render_architecture_diagram()

section_header("Intelligence Modules", "🔬")
render_module_cards()

render_footer()
