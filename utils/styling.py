"""ISRO / NASA Earth Observatory theme for KRISHI_DRISHTI."""

import streamlit as st

PRIMARY = "#0B1F3A"
SECONDARY = "#1E88E5"
ACCENT = "#4CAF50"
SURFACE = "#102542"
TEXT = "#FFFFFF"
MUTED = "#94A3B8"
GLOW = "rgba(30, 136, 229, 0.45)"

FOOTER_TEXT = "Developed for KRISHI_DRISHTI — satellite-powered field intelligence."


def apply_page_config(page_title: str = "KRISHI_DRISHTI", icon: str = "🌾") -> None:
    st.set_page_config(
        page_title=f"{page_title} | KRISHI_DRISHTI",
        page_icon=icon,
        layout="wide",
        initial_sidebar_state="expanded",
    )


def inject_custom_css() -> None:
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Exo+2:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

            html, body, [class*="css"] {{
                font-family: 'Exo 2', sans-serif;
            }}

            .stApp {{
                background: radial-gradient(ellipse at 20% 0%, #0D2847 0%, {PRIMARY} 45%, #050D18 100%);
            }}

            .main .block-container {{
                padding-top: 1rem;
                padding-bottom: 2rem;
                max-width: 100%;
                padding-left: 1.5rem;
                padding-right: 1.5rem;
            }}

            /* ── Animations ── */
            @keyframes fadeIn {{
                from {{ opacity: 0; }}
                to {{ opacity: 1; }}
            }}
            @keyframes fadeInUp {{
                from {{ opacity: 0; transform: translateY(18px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
            @keyframes pulse {{
                0%, 100% {{ opacity: 1; transform: scale(1); }}
                50% {{ opacity: 0.45; transform: scale(0.85); }}
            }}
            @keyframes scanline {{
                0% {{ top: -10%; }}
                100% {{ top: 110%; }}
            }}
            @keyframes shimmer {{
                0% {{ background-position: -200% center; }}
                100% {{ background-position: 200% center; }}
            }}
            @keyframes borderGlow {{
                0%, 100% {{ box-shadow: 0 0 12px rgba(30,136,229,0.2); }}
                50% {{ box-shadow: 0 0 24px rgba(76,175,80,0.35); }}
            }}

            .fade-in {{ animation: fadeIn 0.6s ease-out; }}
            .fade-in-up {{ animation: fadeInUp 0.55s ease-out both; }}

            /* ── Status bar ── */
            .eo-status-bar {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                background: rgba(16, 37, 66, 0.85);
                border: 1px solid rgba(30, 136, 229, 0.25);
                border-radius: 10px;
                padding: 0.5rem 1.25rem;
                margin-bottom: 1rem;
                font-size: 0.78rem;
                letter-spacing: 0.06em;
                backdrop-filter: blur(8px);
            }}
            .eo-status-left, .eo-status-right {{
                display: flex;
                align-items: center;
                gap: 0.75rem;
                flex-wrap: wrap;
            }}
            .live-dot {{
                display: inline-block;
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: {ACCENT};
                box-shadow: 0 0 8px {ACCENT};
                animation: pulse 1.8s ease-in-out infinite;
            }}
            .live-dot.sm {{ width: 6px; height: 6px; }}
            .live-label {{
                color: {ACCENT};
                font-weight: 700;
                font-family: 'JetBrains Mono', monospace;
            }}
            .eo-divider {{ color: rgba(255,255,255,0.15); }}
            .eo-meta {{ color: {MUTED}; }}
            .eo-badge-active {{
                color: {ACCENT};
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.72rem;
            }}

            /* ── Hero ── */
            .hero-banner {{
                position: relative;
                overflow: hidden;
                background: linear-gradient(135deg, {PRIMARY} 0%, #0D2847 40%, #0A1628 100%);
                border: 1px solid rgba(30, 136, 229, 0.35);
                border-radius: 20px;
                padding: 2rem 2.5rem;
                margin-bottom: 1.25rem;
                box-shadow: 0 16px 48px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(255,255,255,0.05);
            }}
            .hero-content {{
                display: flex;
                align-items: flex-start;
                gap: 1.5rem;
                position: relative;
                z-index: 2;
            }}
            .hero-icon {{
                font-size: 3rem;
                line-height: 1;
                filter: drop-shadow(0 0 16px rgba(30,136,229,0.6));
                animation: borderGlow 3s ease-in-out infinite;
            }}
            .hero-grid {{
                position: absolute;
                inset: 0;
                background-image:
                    linear-gradient(rgba(30,136,229,0.04) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(30,136,229,0.04) 1px, transparent 1px);
                background-size: 40px 40px;
                z-index: 0;
            }}
            .hero-scanline {{
                position: absolute;
                left: 0; right: 0;
                height: 2px;
                background: linear-gradient(90deg, transparent, rgba(76,175,80,0.4), transparent);
                animation: scanline 4s linear infinite;
                z-index: 1;
                pointer-events: none;
            }}
            .hero-banner h1 {{
                color: {TEXT};
                font-size: 2.4rem;
                font-weight: 800;
                margin: 0.5rem 0 0.4rem;
                letter-spacing: -0.02em;
            }}
            .hero-banner p {{
                color: {MUTED};
                font-size: 1.05rem;
                line-height: 1.65;
                margin: 0;
                max-width: 820px;
            }}

            .badge-isro {{
                display: inline-block;
                background: rgba(30, 136, 229, 0.12);
                color: {SECONDARY};
                border: 1px solid rgba(30, 136, 229, 0.35);
                border-radius: 999px;
                padding: 0.2rem 0.75rem;
                font-size: 0.68rem;
                font-weight: 700;
                letter-spacing: 0.08em;
                margin-right: 0.4rem;
                font-family: 'JetBrains Mono', monospace;
            }}

            /* ── KPI cards ── */
            .kpi-card {{
                position: relative;
                border-radius: 16px;
                padding: 1px;
                margin-bottom: 0.75rem;
                overflow: hidden;
                transition: transform 0.25s ease, box-shadow 0.25s ease;
            }}
            .kpi-card:hover {{
                transform: translateY(-4px);
            }}
            .kpi-glow {{
                position: absolute;
                inset: 0;
                opacity: 0.5;
                filter: blur(20px);
                z-index: 0;
            }}
            .kpi-inner {{
                position: relative;
                z-index: 1;
                display: flex;
                align-items: center;
                gap: 1rem;
                padding: 1.1rem 1.25rem;
                border-radius: 15px;
                background: rgba(11, 31, 58, 0.92);
                border: 1px solid rgba(255,255,255,0.06);
            }}
            .kpi-blue .kpi-glow {{ background: linear-gradient(135deg, {SECONDARY}, #1565C0); }}
            .kpi-green .kpi-glow {{ background: linear-gradient(135deg, {ACCENT}, #2E7D32); }}
            .kpi-teal .kpi-glow {{ background: linear-gradient(135deg, #26C6DA, #00838F); }}
            .kpi-amber .kpi-glow {{ background: linear-gradient(135deg, #FFB74D, #F57C00); }}
            .kpi-purple .kpi-glow {{ background: linear-gradient(135deg, #AB47BC, #6A1B9A); }}

            .kpi-icon-wrap {{
                font-size: 1.75rem;
                width: 52px;
                height: 52px;
                display: flex;
                align-items: center;
                justify-content: center;
                border-radius: 12px;
                background: rgba(255,255,255,0.05);
                border: 1px solid rgba(255,255,255,0.08);
                flex-shrink: 0;
            }}
            .kpi-label {{
                color: {MUTED};
                font-size: 0.72rem;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.08em;
            }}
            .kpi-value {{
                color: {TEXT};
                font-size: 1.85rem;
                font-weight: 800;
                line-height: 1.1;
                font-family: 'JetBrains Mono', monospace;
            }}
            .kpi-delta {{
                font-size: 0.78rem;
                margin-top: 0.2rem;
                display: flex;
                align-items: center;
                gap: 0.25rem;
            }}
            .trend-up {{ color: {ACCENT}; }}
            .trend-down {{ color: #EF5350; }}
            .trend-neutral {{ color: {SECONDARY}; }}
            .trend-arrow {{ font-size: 0.65rem; }}

            /* ── Legacy agri-card ── */
            .agri-card {{
                background: linear-gradient(145deg, {SURFACE} 0%, {PRIMARY} 100%);
                border: 1px solid rgba(30, 136, 229, 0.25);
                border-radius: 16px;
                padding: 1.25rem 1.5rem;
                margin-bottom: 1rem;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
                transition: transform 0.2s ease;
            }}
            .agri-card:hover {{ transform: translateY(-2px); }}

            /* ── Module cards ── */
            .module-card {{
                border-radius: 14px;
                padding: 1.25rem;
                margin-bottom: 0.5rem;
                border: 1px solid rgba(255,255,255,0.07);
                background: rgba(16,37,66,0.7);
                transition: all 0.25s ease;
                min-height: 140px;
            }}
            .module-card:hover {{
                transform: translateY(-3px);
                border-color: rgba(30,136,229,0.4);
                box-shadow: 0 8px 28px rgba(0,0,0,0.35);
            }}
            .module-blue {{ border-top: 3px solid {SECONDARY}; }}
            .module-green {{ border-top: 3px solid {ACCENT}; }}
            .module-amber {{ border-top: 3px solid #FFB74D; }}
            .module-teal {{ border-top: 3px solid #26C6DA; }}
            .module-icon {{ font-size: 1.75rem; margin-bottom: 0.5rem; }}
            .module-title {{ color: {TEXT}; font-weight: 700; font-size: 0.95rem; margin-bottom: 0.35rem; }}
            .module-desc {{ color: {MUTED}; font-size: 0.82rem; line-height: 1.5; }}

            /* ── Section headers ── */
            .section-title {{
                color: {TEXT};
                font-size: 1.2rem;
                font-weight: 700;
                display: flex;
                align-items: center;
                gap: 0.6rem;
                margin: 1.75rem 0 0.85rem;
                letter-spacing: 0.02em;
            }}
            .section-title::before {{
                content: '';
                display: inline-block;
                width: 4px;
                height: 1.2rem;
                background: linear-gradient(180deg, {ACCENT}, {SECONDARY});
                border-radius: 2px;
            }}

            /* ── EO Map viewport ── */
            .eo-map-viewport {{
                border: 1px solid rgba(30, 136, 229, 0.35);
                border-radius: 16px;
                overflow: hidden;
                margin-bottom: 0.35rem;
                background: #050D18;
                box-shadow: 0 16px 48px rgba(0,0,0,0.55);
                animation: fadeInUp 0.5s ease-out;
            }}
            .eo-map-fullscreen {{
                border: 2px solid {SECONDARY};
                box-shadow: 0 0 48px rgba(30,136,229,0.25);
            }}

            .map-legend {{
                display: flex;
                align-items: center;
                flex-wrap: wrap;
                gap: 0.75rem 1.25rem;
                background: rgba(11, 31, 58, 0.92);
                border: 1px solid rgba(30, 136, 229, 0.25);
                border-radius: 10px;
                padding: 0.55rem 1rem;
                margin: 0.35rem 0 0.65rem;
            }}
            .legend-title {{
                color: {SECONDARY};
                font-size: 0.72rem;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                font-family: 'JetBrains Mono', monospace;
                margin-right: 0.5rem;
            }}
            .legend-items {{
                display: flex;
                flex-wrap: wrap;
                gap: 0.65rem 1rem;
            }}
            .legend-item {{
                display: flex;
                align-items: center;
                gap: 0.35rem;
            }}
            .legend-swatch {{
                width: 14px;
                height: 14px;
                border-radius: 3px;
                border: 1px solid rgba(255,255,255,0.25);
                box-shadow: 0 0 6px rgba(0,0,0,0.4);
            }}
            .legend-label {{
                color: {MUTED};
                font-size: 0.78rem;
            }}

            .gmap-toolbar-label {{
                color: {MUTED};
                font-size: 0.72rem;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                margin: 0.5rem 0 0.25rem;
            }}

            .map-viewport {{
                border: 1px solid rgba(30, 136, 229, 0.3);
                border-radius: 16px;
                overflow: hidden;
                margin-bottom: 0.5rem;
                background: #050D18;
                box-shadow: 0 12px 40px rgba(0,0,0,0.45);
            }}
            .map-fullscreen {{
                position: relative;
                z-index: 100;
                border: 2px solid {SECONDARY};
                box-shadow: 0 0 40px rgba(30,136,229,0.3);
            }}
            .map-chrome {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 0.65rem 1.1rem;
                background: linear-gradient(90deg, rgba(11,31,58,0.95), rgba(16,37,66,0.9));
                border-bottom: 1px solid rgba(30,136,229,0.2);
            }}
            .map-chrome-left {{
                display: flex;
                align-items: center;
                gap: 0.65rem;
            }}
            .map-chrome-icon {{ font-size: 1.25rem; }}
            .map-chrome-title {{
                color: {TEXT};
                font-weight: 700;
                font-size: 0.9rem;
            }}
            .map-chrome-sub {{
                color: {MUTED};
                font-size: 0.72rem;
            }}
            .map-chrome-right {{
                display: flex;
                align-items: center;
                gap: 0.5rem;
            }}
            .map-layer-tag {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.62rem;
                padding: 0.15rem 0.5rem;
                border-radius: 4px;
                background: rgba(30,136,229,0.15);
                color: {SECONDARY};
                border: 1px solid rgba(30,136,229,0.25);
            }}
            .map-layer-tag.accent {{
                background: rgba(76,175,80,0.12);
                color: {ACCENT};
                border-color: rgba(76,175,80,0.25);
            }}
            .map-fullscreen-hint {{
                text-align: center;
                color: {MUTED};
                font-size: 0.8rem;
                padding: 0.5rem;
            }}

            /* ── Pipeline ── */
            .pipeline-step {{
                background: rgba(16,37,66,0.8);
                border: 1px solid rgba(76, 175, 80, 0.25);
                border-radius: 12px;
                padding: 0.75rem 1.25rem;
                text-align: center;
                color: {TEXT};
                font-weight: 600;
                margin: 0.25rem 0;
                transition: border-color 0.2s;
            }}
            .pipeline-step:hover {{ border-color: {ACCENT}; }}
            .pipeline-arrow {{
                text-align: center;
                color: {ACCENT};
                font-size: 1.25rem;
                margin: 0.1rem 0;
            }}

            /* ── Sidebar ── */
            div[data-testid="stSidebar"] {{
                background: linear-gradient(180deg, {PRIMARY} 0%, #050D18 100%);
                border-right: 1px solid rgba(30,136,229,0.15);
            }}
            .sidebar-brand {{
                text-align: center;
                padding: 0.5rem 0 1rem;
            }}
            .sidebar-logo {{
                font-size: 2.5rem;
                filter: drop-shadow(0 0 12px rgba(30,136,229,0.5));
            }}
            .sidebar-title {{
                color: {TEXT};
                font-weight: 800;
                font-size: 1.15rem;
                letter-spacing: 0.04em;
            }}
            .sidebar-sub {{
                color: {MUTED};
                font-size: 0.72rem;
                letter-spacing: 0.06em;
                text-transform: uppercase;
            }}
            .sidebar-mission {{
                display: flex;
                align-items: center;
                gap: 0.5rem;
                font-size: 0.78rem;
                color: {MUTED};
                padding: 0.25rem 0;
            }}
            .sidebar-quick-card {{
                background: rgba(11, 31, 58, 0.82);
                border: 1px solid rgba(30, 136, 229, 0.22);
                border-radius: 12px;
                padding: 0.75rem 0.8rem;
                margin: 0.35rem 0 0.5rem;
            }}
            .sidebar-quick-title {{
                color: {TEXT};
                font-size: 0.8rem;
                font-weight: 700;
                margin-bottom: 0.4rem;
            }}
            .sidebar-quick-item {{
                color: {MUTED};
                font-size: 0.76rem;
                margin: 0.2rem 0;
            }}

            [data-testid="stSidebarNav"] a {{
                border-radius: 8px !important;
                transition: background 0.2s !important;
            }}
            [data-testid="stSidebarNav"] a:hover {{
                background: rgba(30, 136, 229, 0.18) !important;
            }}

            /* ── Footer ── */
            .app-footer {{
                text-align: center;
                color: {MUTED};
                font-size: 0.82rem;
                padding: 1.75rem 0 0.5rem;
                border-top: 1px solid rgba(30, 136, 229, 0.15);
                margin-top: 2.5rem;
                letter-spacing: 0.04em;
            }}

            /* ── Streamlit widgets ── */
            div[data-testid="stMetric"] {{
                background: {SURFACE};
                border-radius: 12px;
                padding: 0.75rem 1rem;
                border: 1px solid rgba(30, 136, 229, 0.2);
            }}

            .stTabs [data-baseweb="tab-list"] {{
                gap: 4px;
                background: rgba(16,37,66,0.5);
                border-radius: 10px;
                padding: 4px;
            }}
            .stTabs [data-baseweb="tab"] {{
                border-radius: 8px;
                font-weight: 600;
            }}

            iframe {{
                border-radius: 0 0 14px 14px !important;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def inject_map_viewport_css() -> None:
    """Ensure map CSS is loaded (called by map renderer)."""
    pass


def section_header(title: str, icon: str = "") -> None:
    prefix = f"{icon} " if icon else ""
    st.markdown(f'<p class="section-title">{prefix}{title}</p>', unsafe_allow_html=True)


def render_footer() -> None:
    st.markdown(
        f"""
        <div class="app-footer fade-in">
            🛰️ {FOOTER_TEXT}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_architecture_diagram() -> None:
    steps = [
        ("🛰️", "Satellite Data", "Sentinel-1 & Sentinel-2"),
        ("⚙️", "Feature Engineering", "80 spectral indices"),
        ("🔀", "Hierarchical Classification", "Category → Crop"),
        ("🌲", "Ensemble Models", "Random Forest + XGBoost"),
        ("📊", "Intelligence Dashboard", "Maps · Analytics · Alerts"),
    ]
    html = ['<div class="pipeline-wrap fade-in" style="max-width:680px;margin:0 auto;">']
    for i, (icon, title, sub) in enumerate(steps):
        html.append(
            f'<div class="pipeline-step">'
            f'{icon} <b>{title}</b><br>'
            f'<span style="color:{MUTED};font-size:0.82rem;font-weight:400;">{sub}</span>'
            f'</div>'
        )
        if i < len(steps) - 1:
            html.append('<div class="pipeline-arrow">↓</div>')
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def render_model_pipeline() -> None:
    steps = [
        "🛰️ Satellite Data",
        "⚙️ Feature Engineering",
        "🔀 Hierarchical Classification",
        "🌲 Random Forest",
        "🚀 XGBoost",
        "🌾 Crop Prediction",
    ]
    html = ['<div style="max-width:420px;margin:0 auto;">']
    for i, step in enumerate(steps):
        html.append(f'<div class="pipeline-step">{step}</div>')
        if i < len(steps) - 1:
            html.append('<div class="pipeline-arrow">↓</div>')
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def plotly_layout_defaults() -> dict:
    return {
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": SURFACE,
        "font": {"color": TEXT, "family": "Exo 2, sans-serif"},
        "colorway": [SECONDARY, ACCENT, "#FFB74D", "#E53935", "#AB47BC", "#26C6DA"],
        "margin": {"l": 40, "r": 20, "t": 50, "b": 40},
        "xaxis": {"gridcolor": "rgba(255,255,255,0.06)", "zerolinecolor": "rgba(255,255,255,0.12)"},
        "yaxis": {"gridcolor": "rgba(255,255,255,0.06)", "zerolinecolor": "rgba(255,255,255,0.12)"},
    }
