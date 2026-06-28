"""ISRO EO dashboard map UI — legends, zoom controls, full-width viewport."""

import streamlit as st

from utils.styling import plotly_layout_defaults, render_architecture_diagram, render_footer, render_model_pipeline, section_header

ICONS = {
    "satellite": "🛰️",
    "fields": "🌍",
    "crops": "🌾",
    "observations": "📡",
    "models": "🧠",
    "ndvi": "🌿",
    "ndwi": "💧",
    "drought": "🏜️",
    "health": "💚",
    "canal": "🚰",
    "analytics": "📊",
    "upload": "📤",
    "confidence": "🎯",
    "priority": "⚠️",
    "water": "💦",
}


def _init_map_session(map_key: str) -> None:
    """Default session state for Google Maps–style controls."""
    defaults = {
        f"gmap_type_{map_key}": "satellite",
        f"gmap_labels_{map_key}": True,
        f"pitch_{map_key}": 0,
        f"eo_zoom_{map_key}": 0.0,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _resolve_view_from_session(map_key: str) -> dict:
    """Read map view settings from session state (no widgets)."""
    from utils.map_generator import BASEMAP_THEMES, get_basemap_options, resolve_google_basemap

    type_key = f"gmap_type_{map_key}"
    labels_key = f"gmap_labels_{map_key}"
    extra_key = f"extra_basemap_{map_key}"

    map_type = st.session_state.get(type_key, "satellite")
    show_labels = st.session_state.get(labels_key, True)
    basemap, basemap_label = resolve_google_basemap(map_type, show_labels)

    extra = st.session_state.get(extra_key, "— Use Map type above —")
    if extra != "— Use Map type above —":
        options = get_basemap_options()
        if extra in options:
            basemap = options[extra]
            basemap_label = extra

    zoom_offset = st.session_state.get(f"eo_zoom_{map_key}", 0.0)
    base_zoom = st.session_state.get(f"zoom_{map_key}", 10.0)

    return {
        "zoom": base_zoom + zoom_offset,
        "pitch": st.session_state.get(f"pitch_{map_key}", 0 if map_type == "satellite" else 45),
        "bearing": st.session_state.get(f"bearing_{map_key}", 0 if map_type == "satellite" else -12),
        "basemap": basemap,
        "basemap_label": basemap_label,
        "map_type": map_type,
        "theme_caption": BASEMAP_THEMES[basemap]["description"],
    }


def render_status_bar(region: str = "Karnataka, India", basemap_label: str = "Satellite + Labels") -> None:
    st.markdown(
        f"""
        <div class="eo-status-bar fade-in">
            <div class="eo-status-left">
                <span class="live-dot"></span>
                <span class="live-label">KRISHI_DRISHTI MISSION CONSOLE</span>
                <span class="eo-divider">|</span>
                <span class="eo-meta">Sentinel-1</span>
                <span class="eo-meta">Sentinel-2</span>
            </div>
            <div class="eo-status-right">
                <span class="eo-badge-active">● {basemap_label.upper()}</span>
                <span class="eo-meta">{region}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_hero(title: str, subtitle: str, icon: str = "🛰️", badges: list[str] | None = None) -> None:
    badges = badges or ["KRISHI_DRISHTI", "FIELD INTELLIGENCE", "SATELLITE MONITORING"]
    badge_html = "".join(f'<span class="badge-isro">{b}</span>' for b in badges)
    st.markdown(
        f"""
        <div class="hero-banner hero-animated fade-in">
            <div class="hero-scanline"></div>
            <div class="hero-grid"></div>
            <div class="hero-content">
                <div class="hero-icon">{icon}</div>
                <div>
                    {badge_html}
                    <h1>{title}</h1>
                    <p>{subtitle}</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(title: str, value: str, delta: str = "", icon: str = "📊", variant: str = "blue", trend: str = "neutral") -> None:
    trend_icons = {"up": "▲", "down": "▼", "neutral": "◆"}
    delta_html = (
        f'<div class="kpi-delta trend-{trend}"><span class="trend-arrow">{trend_icons.get(trend, "◆")}</span> {delta}</div>'
        if delta else ""
    )
    st.markdown(
        f"""
        <div class="kpi-card kpi-{variant} fade-in-up">
            <div class="kpi-glow"></div>
            <div class="kpi-inner">
                <div class="kpi-icon-wrap">{icon}</div>
                <div class="kpi-body">
                    <div class="kpi-label">{title}</div>
                    <div class="kpi-value">{value}</div>
                    {delta_html}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(title: str, value: str, delta: str = "", icon: str = "📊", variant: str = "blue") -> None:
    kpi_card(title, value, delta, icon=icon, variant=variant)


def map_view_controls(map_key: str) -> dict:
    """Compact and efficient sidebar controls for the map views."""
    from utils.map_generator import get_basemap_options

    _init_map_session(map_key)
    type_key = f"gmap_type_{map_key}"
    labels_key = f"gmap_labels_{map_key}"
    pitch_key = f"pitch_{map_key}"
    prev_key = f"gmap_prev_{map_key}"

    with st.sidebar.expander("🧭 Map controls", expanded=True):
        map_type = st.radio(
            "View mode",
            options=["default", "satellite"],
            format_func=lambda x: "Default" if x == "default" else "Satellite",
            key=type_key,
            horizontal=True,
        )

        if map_type == "satellite":
            st.checkbox(
                "Show labels",
                key=labels_key,
                help="Show roads and place names over satellite imagery",
            )

        if st.session_state.get(prev_key) != map_type:
            st.session_state[pitch_key] = 0 if map_type == "satellite" else 45
            st.session_state[prev_key] = map_type

        options = get_basemap_options()
        st.selectbox(
            "Basemap style",
            ["— Use map type above —"] + list(options.keys()),
            key=f"extra_basemap_{map_key}",
        )

        st.slider("Zoom", 6.0, 15.0, 10.0, 0.5, key=f"zoom_{map_key}")
        st.slider(
            "Tilt",
            0,
            45,
            key=pitch_key,
            help="Keep this low for a flatter, more realistic field view",
        )
        st.slider("Rotation", -45, 45, 0 if map_type == "satellite" else -12, 3, key=f"bearing_{map_key}")

    view = _resolve_view_from_session(map_key)
    st.sidebar.caption(view["theme_caption"])

    return view


def _render_google_map_type_toolbar(map_key: str) -> None:
    """Quick Default | Satellite | Labels toggle above the map (no duplicate widget keys)."""
    type_key = f"gmap_type_{map_key}"
    labels_key = f"gmap_labels_{map_key}"
    pitch_key = f"pitch_{map_key}"

    _init_map_session(map_key)
    map_type = st.session_state.get(type_key, "satellite")

    st.markdown('<div class="gmap-toolbar-label">Map type</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns([1.2, 1.2, 1.2, 5])

    with c1:
        if st.button(
            "Default",
            key=f"gmap_tb_default_{map_key}",
            type="primary" if map_type == "default" else "secondary",
            use_container_width=True,
        ):
            st.session_state[type_key] = "default"
            st.session_state[pitch_key] = 45
            st.rerun()

    with c2:
        if st.button(
            "Satellite",
            key=f"gmap_tb_satellite_{map_key}",
            type="primary" if map_type == "satellite" else "secondary",
            use_container_width=True,
        ):
            st.session_state[type_key] = "satellite"
            st.session_state[pitch_key] = 0
            st.rerun()

    with c3:
        if map_type == "satellite":
            labels_on = st.session_state.get(labels_key, True)
            toggle_label = "Labels: ON" if labels_on else "Labels: OFF"
            if st.button(toggle_label, key=f"gmap_tb_labels_{map_key}", use_container_width=True):
                st.session_state[labels_key] = not labels_on
                st.rerun()


def render_map_legend(title: str, items: list[tuple[str, str]], show_gradient: bool = False) -> None:
    rows = "".join(
        f'<div class="legend-item"><span class="legend-swatch" style="background:{color};"></span>'
        f'<span class="legend-label">{label}</span></div>'
        for color, label in items
    )
    # Build gradient bar from legend colors when requested
    gradient_html = ""
    if show_gradient and len(items) >= 2:
        colors_css = ", ".join(color for color, _ in items)
        gradient_html = (
            f'<div style="height:6px; border-radius:3px; margin:8px 0 4px 0; '
            f'background:linear-gradient(to right, {colors_css}); '
            f'box-shadow:0 0 8px rgba(30,136,229,0.2);"></div>'
            f'<div style="display:flex; justify-content:space-between; font-size:9px; '
            f'color:#90A4AE; margin-bottom:4px;">'
            f'<span>{items[0][1]}</span><span>{items[-1][1]}</span></div>'
        )
    st.markdown(
        f"""
        <div class="map-legend fade-in">
            <div class="legend-title">{title}</div>
            {gradient_html}
            <div class="legend-items">{rows}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_eo_map(
    deck,
    map_key: str = "main",
    title: str = "Earth Observation Layer",
    subtitle: str = "Satellite imagery · Labels · Field intelligence overlay",
    legend_title: str = "Legend",
    legend_items: list[tuple[str, str]] | None = None,
    height: int = 640,
    basemap_label: str = "Satellite + Labels",
) -> None:
    fs_key = f"eo_fs_{map_key}"
    zoom_key = f"eo_zoom_{map_key}"
    is_fs = st.session_state.get(fs_key, False)

    _render_google_map_type_toolbar(map_key)

    ctrl1, ctrl2, ctrl3, ctrl4, ctrl5 = st.columns([1, 1, 1, 1.2, 5])
    with ctrl1:
        if st.button("In", key=f"zin_{map_key}", help="Zoom in"):
            st.session_state[zoom_key] = min(st.session_state.get(zoom_key, 0.0) + 0.5, 4.0)
            st.rerun()
    with ctrl2:
        if st.button("Out", key=f"zout_{map_key}", help="Zoom out"):
            st.session_state[zoom_key] = max(st.session_state.get(zoom_key, 0.0) - 0.5, -4.0)
            st.rerun()
    with ctrl3:
        if st.button("Reset", key=f"zreset_{map_key}", help="Reset zoom offset"):
            st.session_state[zoom_key] = 0.0
            st.rerun()
    with ctrl4:
        fs_label = "Exit Full" if is_fs else "Full"
        if st.button(fs_label, key=f"fs_{map_key}", help="Toggle fullscreen"):
            st.session_state[fs_key] = not is_fs
            st.rerun()

    map_h = 900 if is_fs else height
    container_cls = "eo-map-viewport eo-map-fullscreen fade-in" if is_fs else "eo-map-viewport fade-in"

    st.markdown(
        f"""
        <div class="{container_cls}">
            <div class="map-chrome">
                <div class="map-chrome-left">
                    <span class="map-chrome-icon">🛰️</span>
                    <div>
                        <div class="map-chrome-title">{title}</div>
                        <div class="map-chrome-sub">{subtitle}</div>
                    </div>
                </div>
                <div class="map-chrome-right">
                    <span class="live-dot sm"></span>
                    <span class="map-layer-tag" style="background:rgba(76,175,80,0.18); color:#69F0AE; border:1px solid rgba(76,175,80,0.3);">MULTI-LAYER</span>
                    <span class="map-layer-tag">DECK.GL</span>
                    <span class="map-layer-tag accent">SATELLITE EO</span>
                    <span class="map-layer-tag">{basemap_label}</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Show gradient bar for continuous-scale legends (stress, drought, health, canal)
    is_continuous = map_key in ("water", "drought", "health", "canal")
    if legend_items:
        render_map_legend(legend_title, legend_items, show_gradient=is_continuous)

    st.pydeck_chart(deck, use_container_width=True, height=map_h)


def render_satellite_map(deck, **kwargs) -> None:
    render_eo_map(deck, **kwargs)


def render_module_cards() -> None:
    modules = [
        ("🌾", "Crop Intelligence", "Simple field-based crop classification on real coordinates.", "green"),
        ("💧", "Hydrological Stress", "Easy-to-read water stress hotspots from NDWI values.", "blue"),
        ("🏜️", "Drought Early Warning", "Clear vegetation stress patterns with a flat map view.", "amber"),
        ("🚰", "Canal Decision Support", "Practical irrigation priority analysis for field teams.", "teal"),
    ]
    cols = st.columns(4)
    for col, (icon, mtitle, desc, variant) in zip(cols, modules):
        with col:
            st.markdown(
                f"""
                <div class="module-card module-{variant} fade-in-up">
                    <div class="module-icon">{icon}</div>
                    <div class="module-title">{mtitle}</div>
                    <div class="module-desc">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def sidebar_controls(active: str = "") -> None:
    st.sidebar.markdown(
        """
        <div class="sidebar-brand fade-in">
            <div class="sidebar-logo">🌾</div>
            <div class="sidebar-title">KRISHI_DRISHTI</div>
            <div class="sidebar-sub">Satellite crop intelligence</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown(
        """
        <div class="sidebar-quick-card">
            <div class="sidebar-quick-title">Quick workflow</div>
            <div class="sidebar-quick-item">1. Pick a monitoring module</div>
            <div class="sidebar-quick-item">2. Adjust map filters</div>
            <div class="sidebar-quick-item">3. Review field insights</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.caption("Tip: keep controls simple and focus on real field locations.")
    st.sidebar.divider()


__all__ = [
    "ICONS",
    "render_status_bar",
    "render_hero",
    "kpi_card",
    "metric_card",
    "map_view_controls",
    "render_map_legend",
    "render_eo_map",
    "render_satellite_map",
    "render_module_cards",
    "sidebar_controls",
    "section_header",
    "render_footer",
    "render_architecture_diagram",
    "render_model_pipeline",
    "plotly_layout_defaults",
]
