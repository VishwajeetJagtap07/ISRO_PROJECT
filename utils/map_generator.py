"""PyDeck EO maps — premium multi-layer composites with 3D extrusions,
heatmaps, arc connections, and glassmorphism tooltips.
"""

import pandas as pd
import numpy as np
import pydeck as pdk

# ── Raster tile sources (no API key) ─────────────────────────────────────────
ESRI_WORLD_IMAGERY = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
)
ESRI_REFERENCE_LABELS = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places"
    "/MapServer/tile/{z}/{y}/{x}"
)
ESRI_ROAD_LABELS = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Transportation"
    "/MapServer/tile/{z}/{y}/{x}"
)
OSM_STANDARD = "https://tile.openstreetmap.org/{z}/{x}/{y}.png"
OPEN_TOPO = "https://tile.opentopomap.org/{z}/{x}/{y}.png"

# Google Maps–style: Satellite + Labels (Default | Satellite toggle + Labels checkbox)
SATELLITE_TILES = [(ESRI_WORLD_IMAGERY, 1.0)]
HYBRID_TILES = [
    (ESRI_WORLD_IMAGERY, 1.0),
    (ESRI_ROAD_LABELS, 0.9),
    (ESRI_REFERENCE_LABELS, 0.92),
]

BASEMAP_THEMES: dict[str, dict] = {
    "light": {
        "label": "Default",
        "icon": "🗺️",
        "map_style": "light",
        "tiles_config": [],
        "description": "Google Maps default — light street map",
    },
    "dark": {
        "label": "Dark",
        "icon": "🌙",
        "map_style": "dark",
        "tiles_config": [],
        "description": "ISRO EO console dark base",
    },
    "road": {
        "label": "Roads",
        "icon": "🛣️",
        "map_style": "road",
        "tiles_config": [],
        "description": "Street map with road network",
    },
    "standard": {
        "label": "Standard",
        "icon": "🗺️",
        "map_style": None,
        "tiles_config": [(OSM_STANDARD, 1.0)],
        "description": "OpenStreetMap with place names",
    },
    "satellite": {
        "label": "Satellite",
        "icon": "🛰️",
        "map_style": None,
        "tiles_config": SATELLITE_TILES,
        "description": "Aerial satellite imagery (no labels)",
    },
    "hybrid": {
        "label": "Satellite + Labels",
        "icon": "🌍",
        "map_style": None,
        "tiles_config": HYBRID_TILES,
        "description": "Google Maps satellite view with roads & place labels",
    },
    "terrain": {
        "label": "Terrain",
        "icon": "⛰️",
        "map_style": None,
        "tiles_config": [(OPEN_TOPO, 1.0)],
        "description": "Topographic terrain map",
    },
}

DEFAULT_BASEMAP = "hybrid"

# ── Enhanced crop color palette ──────────────────────────────────────────────
CROP_COLORS = {
    "Ragi": [245, 158, 11, 230],
    "Coconut": [34, 197, 94, 230],
    "Mangoes": [234, 179, 8, 230],
    "Fallow": [148, 163, 184, 210],
    "Sugarcane": [22, 163, 74, 230],
    "Maize": [250, 204, 21, 230],
    "Maize-H": [250, 204, 21, 230],
    "Groundnut": [160, 98, 7, 230],
    "Cotton": [236, 72, 153, 230],
    "Paddy": [59, 130, 246, 230],
    "Chilli": [239, 68, 68, 230],
    "Tur (Arhar)(Red Gram)": [249, 115, 22, 230],
    "Moong (Green gram)": [132, 204, 22, 230],
    "Betel Nuts (Areca nuts)": [15, 118, 110, 230],
    "NA Land": [100, 116, 139, 210],
}

# Glow colors (lower alpha for base glow underneath columns)
CROP_GLOW_COLORS = {
    k: [v[0], v[1], v[2], 90] for k, v in CROP_COLORS.items()
}

# ── Legends ──────────────────────────────────────────────────────────────────
STRESS_LEGEND = [
    ("#166534", "Very Low"),
    ("#22C55E", "Low"),
    ("#F59E0B", "Moderate"),
    ("#F97316", "Elevated"),
    ("#EF4444", "High"),
    ("#B91C1C", "Severe"),
]

DROUGHT_LEGEND = [
    ("#166534", "Normal"),
    ("#4ADE80", "Mild"),
    ("#FACC15", "Moderate"),
    ("#F97316", "Serious"),
    ("#EF4444", "Severe"),
    ("#7F1D1D", "Extreme"),
]

HEALTH_LEGEND = [
    ("#7F1D1D", "Critical"),
    ("#EF4444", "Poor"),
    ("#F59E0B", "Fair"),
    ("#FACC15", "Moderate"),
    ("#4ADE80", "Good"),
    ("#166534", "Excellent"),
]

CANAL_LEGEND = [
    ("#1D4ED8", "Low Priority"),
    ("#3B82F6", "Below Average"),
    ("#FACC15", "Medium"),
    ("#F97316", "Above Average"),
    ("#EF4444", "High Priority"),
    ("#B91C1C", "Critical"),
]

# ── 6-color ramps for layers (low → high intensity) ─────────────────────────
RAMP_STRESS = [
    [27, 94, 32],     # deep green
    [76, 175, 80],    # green
    [255, 193, 7],    # amber
    [255, 152, 0],    # orange
    [229, 57, 53],    # red
    [183, 28, 28],    # dark red
]

RAMP_DROUGHT = [
    [27, 94, 32],     # deep green
    [102, 187, 106],  # light green
    [253, 216, 53],   # bright yellow
    [255, 152, 0],    # orange
    [229, 57, 53],    # red
    [136, 14, 79],    # deep magenta
]

RAMP_HEALTH = [
    [183, 28, 28],    # dark red (poor)
    [229, 57, 53],    # red
    [255, 183, 77],   # amber
    [205, 220, 57],   # lime
    [102, 187, 106],  # light green
    [27, 94, 32],     # deep green (healthy)
]

RAMP_CANAL = [
    [13, 71, 161],    # deep blue
    [30, 136, 229],   # blue
    [255, 193, 7],    # amber
    [255, 152, 0],    # orange
    [229, 57, 53],    # red
    [183, 28, 28],    # dark red
]

# ── Enhanced tooltip styling ─────────────────────────────────────────────────
TOOLTIP_STYLE = {
    "color": "#E0E0E0",
    "backgroundColor": "rgba(11, 31, 58, 0.92)",
    "fontSize": "13px",
    "fontFamily": "'Inter', 'Segoe UI', sans-serif",
    "borderRadius": "10px",
    "padding": "12px 16px",
    "border": "1px solid rgba(30, 136, 229, 0.35)",
    "boxShadow": "0 8px 32px rgba(0, 0, 0, 0.45), 0 0 12px rgba(30, 136, 229, 0.15)",
    "backdropFilter": "blur(8px)",
    "lineHeight": "1.6",
}


def _circle_polygon(lon: float, lat: float, radius_deg: float = 0.0014, points: int = 24) -> list[list[float]]:
    """Create a small circular polygon around a lat/lon to resemble a field plot."""
    if pd.isna(lon) or pd.isna(lat):
        return []
    coords: list[list[float]] = []
    for idx in range(points):
        angle = 2 * np.pi * idx / points
        coords.append([float(lon) + radius_deg * np.cos(angle), float(lat) + radius_deg * np.sin(angle)])
    coords.append(coords[0])
    return coords


def _build_realistic_field_layers(
    df: pd.DataFrame,
    color_values: list[list[int]],
    label_col: str | None = None,
    label_prefix: str | None = None,
    alpha: int = 190,
    stroke_alpha: int = 220,
) -> list[pdk.Layer]:
    """Build flat circular field markers with light boundaries and optional labels."""
    plot_df = df.copy()
    if "Latitude" not in plot_df.columns or "Longitude" not in plot_df.columns:
        raise ValueError("Mapping data must contain Latitude and Longitude columns.")

    field_data: list[dict] = []
    for idx, row in plot_df.iterrows():
        lon = row.get("Longitude")
        lat = row.get("Latitude")
        color = color_values[idx] if idx < len(color_values) else [30, 136, 229, alpha]
        field_data.append(
            {
                "polygon": _circle_polygon(lon, lat),
                "fill_color": [color[0], color[1], color[2], alpha],
                "line_color": [255, 255, 255, stroke_alpha],
                **{key: row.get(key) for key in plot_df.columns if key not in {"Latitude", "Longitude"}},
            }
        )

    layers: list[pdk.Layer] = [
        pdk.Layer(
            "PolygonLayer",
            data=field_data,
            get_polygon="polygon",
            get_fill_color="fill_color",
            get_line_color="line_color",
            stroked=True,
            filled=True,
            opacity=0.95,
            line_width_min_pixels=1.2,
            pickable=True,
        )
    ]

    boundary_layer = _build_boundary_layer(plot_df)
    if boundary_layer is not None:
        layers.insert(0, boundary_layer)

    if label_col and label_col in plot_df.columns:
        label_df = plot_df[["Latitude", "Longitude", label_col]].dropna()
        label_df = label_df[label_df[label_col].astype(str).str.strip() != ""]
        if not label_df.empty:
            layers.append(
                pdk.Layer(
                    "TextLayer",
                    data=label_df,
                    get_position=["Longitude", "Latitude"],
                    get_text=label_col,
                    get_color=[255, 255, 255, 210],
                    get_size=14,
                    get_background_color=[17, 24, 39, 110],
                    get_text_anchor="middle",
                    get_alignment_baseline="center",
                    pickable=False,
                )
            )

    return layers


def _infer_boundary_group_column(df: pd.DataFrame) -> str | None:
    """Prefer a district/county-like column when it exists in the dataset."""
    candidates = ["District", "County", "Taluk", "Region", "Block", "Village"]
    lower_map = {c.lower(): c for c in df.columns}
    for candidate in candidates:
        if candidate.lower() in lower_map:
            return lower_map[candidate.lower()]
    return None


def _cross(o: tuple[float, float], a: tuple[float, float], b: tuple[float, float]) -> float:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _convex_hull(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Compute a simple 2D convex hull for a set of coordinates."""
    if len(points) <= 1:
        return points
    pts = sorted(set(points))
    if len(pts) <= 1:
        return pts

    lower: list[tuple[float, float]] = []
    for p in pts:
        while len(lower) >= 2 and _cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper: list[tuple[float, float]] = []
    for p in reversed(pts):
        while len(upper) >= 2 and _cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]


def _build_boundary_layer(df: pd.DataFrame, max_groups: int = 12) -> pdk.Layer | None:
    """Create a light boundary overlay from district/county-like groups if available."""
    group_col = _infer_boundary_group_column(df)
    if not group_col or group_col not in df.columns:
        return None

    grouped = df[[group_col, "Latitude", "Longitude"]].dropna()
    grouped = grouped[grouped[group_col].astype(str).str.strip() != ""]
    if grouped.empty:
        return None

    boundary_data: list[dict] = []
    colors = [
        [76, 175, 80, 28],
        [139, 195, 74, 24],
        [205, 220, 57, 24],
        [121, 85, 72, 26],
        [255, 152, 0, 22],
    ]

    for idx, (name, group) in enumerate(grouped.groupby(group_col, sort=False)):
        if idx >= max_groups:
            break
        points = [
            (float(lon), float(lat))
            for lon, lat in group[["Longitude", "Latitude"]].to_numpy()
        ]
        hull = _convex_hull(points)
        if len(hull) < 3:
            continue
        hull_closed = list(hull) + [hull[0]]
        boundary_data.append(
            {
                "polygon": hull_closed,
                "fill_color": colors[idx % len(colors)],
                "line_color": [255, 255, 255, 80],
            }
        )

    if not boundary_data:
        return None

    return pdk.Layer(
        "PolygonLayer",
        data=boundary_data,
        get_polygon="polygon",
        get_fill_color="fill_color",
        get_line_color="line_color",
        stroked=True,
        filled=True,
        opacity=0.55,
        line_width_min_pixels=1,
        pickable=False,
    )


def get_crop_legend_items(crops: list[str]) -> list[tuple[str, str]]:
    """Build legend swatches for visible crop types."""
    hex_map = {
        "Ragi": "#FFB74D", "Coconut": "#4CAF50", "Mangoes": "#E53935", "Fallow": "#9E9E9E",
        "Sugarcane": "#9C27B0", "Maize": "#FFEB3B", "Maize-H": "#FFEB3B", "Groundnut": "#795548",
        "Cotton": "#EC407A", "Paddy": "#2196F3", "Chilli": "#F44336",
        "Tur (Arhar)(Red Gram)": "#FF9800", "Moong (Green gram)": "#8BC34A",
        "Betel Nuts (Areca nuts)": "#009688", "NA Land": "#607D8B",
    }
    return [(hex_map.get(c, "#1E88E5"), c) for c in sorted(crops)]


def get_basemap_options() -> dict[str, str]:
    """Return {display_label: theme_key} for sidebar selector."""
    return {f"{v['icon']} {v['label']}": k for k, v in BASEMAP_THEMES.items()}


def get_basemap_display_name(theme_key: str) -> str:
    theme = BASEMAP_THEMES.get(theme_key, BASEMAP_THEMES[DEFAULT_BASEMAP])
    return f"{theme['icon']} {theme['label']}"


def _tile_layer(url: str, opacity: float = 1.0) -> pdk.Layer:
    return pdk.Layer(
        "TileLayer",
        data=url,
        min_zoom=0,
        max_zoom=19,
        tile_size=256,
        opacity=opacity,
    )


def resolve_google_basemap(map_type: str, show_labels: bool) -> tuple[str, str]:
    """Map Google Maps UI (Default / Satellite + Labels) to internal basemap key."""
    if map_type == "satellite":
        if show_labels:
            return "hybrid", "🛰️ Satellite + Labels"
        return "satellite", "🛰️ Satellite"
    return "light", "🗺️ Default"


def _resolve_basemap(theme_key: str) -> tuple[list[pdk.Layer], str | None]:
    theme = BASEMAP_THEMES.get(theme_key, BASEMAP_THEMES[DEFAULT_BASEMAP])
    tile_layers: list[pdk.Layer] = []
    for url, opacity in theme.get("tiles_config", []):
        tile_layers.append(_tile_layer(url, opacity))
    return tile_layers, theme["map_style"]


def _view_state(
    lat: float,
    lon: float,
    zoom: float = 10,
    pitch: float = 20,
    bearing: float = 0,
) -> pdk.ViewState:
    return pdk.ViewState(
        latitude=lat,
        longitude=lon,
        zoom=zoom,
        pitch=pitch,
        bearing=bearing,
        min_zoom=5,
        max_zoom=16,
    )


def _build_deck(
    layers: list[pdk.Layer],
    lat: float,
    lon: float,
    zoom: float,
    pitch: float,
    bearing: float,
    tooltip: dict,
    basemap: str = DEFAULT_BASEMAP,
) -> pdk.Deck:
    base_layers, map_style = _resolve_basemap(basemap)
    return pdk.Deck(
        layers=base_layers + layers,
        initial_view_state=_view_state(lat, lon, zoom, pitch, bearing),
        map_style=map_style,
        tooltip=tooltip,
    )


# ═══════════════════════════════════════════════════════════════════════════════
#  1) CROP CLASSIFICATION — flat field plots on the map
# ═══════════════════════════════════════════════════════════════════════════════

def create_crop_classification_map(
    df: pd.DataFrame,
    lat: float,
    lon: float,
    zoom: float = 10,
    pitch: float = 20,
    bearing: float = 0,
    basemap: str = DEFAULT_BASEMAP,
) -> pdk.Deck:
    """Render crop points as realistic circular field plots on a satellite-style basemap."""
    plot_df = df.copy()
    plot_df["color"] = plot_df["CropName"].map(
        lambda c: CROP_COLORS.get(c, [30, 136, 229, 230])
    )

    layers = _build_realistic_field_layers(
        plot_df,
        color_values=[list(color) for color in plot_df["color"]],
        label_col="CropName",
    )

    return _build_deck(
        layers,
        lat,
        lon,
        zoom,
        pitch,
        bearing,
        {
            "html": (
                "<div style='font-family: Inter, sans-serif;'>"
                "<div style='font-size:15px; font-weight:700; color:#4FC3F7; margin-bottom:6px;'>"
                "🌾 {CropName}</div>"
                "<div style='display:grid; grid-template-columns:auto 1fr; gap:3px 10px; font-size:12px;'>"
                "<span style='color:#90CAF9;'>NDVI</span><span style='color:#fff;'>{NDVI_mean}</span>"
                "<span style='color:#90CAF9;'>EVI</span><span style='color:#fff;'>{EVI_mean}</span>"
                "<span style='color:#90CAF9;'>Lat</span><span style='color:#fff;'>{Latitude}</span>"
                "<span style='color:#90CAF9;'>Lon</span><span style='color:#fff;'>{Longitude}</span>"
                "</div></div>"
            ),
            "style": TOOLTIP_STYLE,
        },
        basemap,
    )


# ═══════════════════════════════════════════════════════════════════════════════
#  2) WATER STRESS — flat field severity markers
# ═══════════════════════════════════════════════════════════════════════════════

def create_water_stress_map(
    df: pd.DataFrame,
    lat: float,
    lon: float,
    zoom: float = 10,
    pitch: float = 20,
    bearing: float = 0,
    basemap: str = DEFAULT_BASEMAP,
) -> pdk.Deck:
    """Show water stress as flat field plots with severity-based colors."""
    plot_df = df.copy()
    plot_df["stress_weight"] = (-plot_df["NDWI_mean"].fillna(0)).clip(lower=0)
    plot_df["stress_rank"] = pd.cut(
        plot_df["stress_weight"],
        bins=[-1, 0.1, 0.3, 0.6, 1.0],
        labels=["Low", "Moderate", "High", "Severe"],
        include_lowest=True,
    )

    stress_colors = {
        "Low": [22, 163, 74, 220],
        "Moderate": [250, 204, 21, 220],
        "High": [249, 115, 22, 220],
        "Severe": [220, 38, 38, 220],
    }
    plot_df["color"] = plot_df["stress_rank"].map(lambda x: stress_colors.get(str(x), [30, 136, 229, 220]))

    layers = _build_realistic_field_layers(
        plot_df,
        color_values=[list(color) for color in plot_df["color"]],
        label_col="stress_rank",
    )

    return _build_deck(
        layers,
        lat,
        lon,
        zoom,
        pitch,
        bearing,
        {
            "html": (
                "<div style='font-family: Inter, sans-serif;'>"
                "<div style='font-size:15px; font-weight:700; color:#FF7043; margin-bottom:6px;'>"
                "💧 Water Stress Zone</div>"
                "<div style='display:grid; grid-template-columns:auto 1fr; gap:3px 10px; font-size:12px;'>"
                "<span style='color:#FFAB91;'>Stress</span><span style='color:#fff;'>{stress_rank}</span>"
                "<span style='color:#FFAB91;'>NDWI</span><span style='color:#fff;'>{NDWI_mean}</span>"
                "</div></div>"
            ),
            "style": TOOLTIP_STYLE,
        },
        basemap,
    )


# ═══════════════════════════════════════════════════════════════════════════════
#  3) DROUGHT MONITORING — flat field severity markers
# ═══════════════════════════════════════════════════════════════════════════════

def create_drought_map(
    df: pd.DataFrame,
    lat: float,
    lon: float,
    zoom: float = 10,
    pitch: float = 20,
    bearing: float = 0,
    basemap: str = DEFAULT_BASEMAP,
) -> pdk.Deck:
    """Render drought severity as flat field plot markers with clear color coding."""
    plot_df = df.copy()
    severity_colors = {
        "Severe": [136, 14, 79, 220],
        "Moderate": [255, 152, 0, 220],
        "Normal": [76, 175, 80, 220],
    }
    if "drought_category" in plot_df.columns:
        plot_df["drought_category"] = plot_df["drought_category"].astype(str)
        plot_df["color"] = plot_df["drought_category"].map(
            lambda x: severity_colors.get(x, [100, 100, 100, 220])
        )
    else:
        plot_df["color"] = [[100, 100, 100, 220]] * len(plot_df)

    layers = _build_realistic_field_layers(
        plot_df,
        color_values=[list(color) for color in plot_df["color"]],
        label_col="drought_category",
    )

    return _build_deck(
        layers,
        lat,
        lon,
        zoom,
        pitch,
        bearing,
        {
            "html": (
                "<div style='font-family: Inter, sans-serif;'>"
                "<div style='font-size:15px; font-weight:700; color:#FDD835; margin-bottom:6px;'>"
                "🏜️ Drought Zone</div>"
                "<div style='display:grid; grid-template-columns:auto 1fr; gap:3px 10px; font-size:12px;'>"
                "<span style='color:#FFF176;'>Severity</span><span style='color:#fff;'>{drought_category}</span>"
                "<span style='color:#FFF176;'>NDVI</span><span style='color:#fff;'>{NDVI_mean}</span>"
                "</div></div>"
            ),
            "style": TOOLTIP_STYLE,
        },
        basemap,
    )


# ═══════════════════════════════════════════════════════════════════════════════
#  4) CROP HEALTH — flat field plots with health status
# ═══════════════════════════════════════════════════════════════════════════════

def create_health_map(
    df: pd.DataFrame,
    lat: float,
    lon: float,
    zoom: float = 10,
    pitch: float = 20,
    bearing: float = 0,
    basemap: str = DEFAULT_BASEMAP,
) -> pdk.Deck:
    """Render crop health as flat field plots using clear health colors."""
    health_colors = {
        "Poor": [183, 28, 28, 230],
        "Moderate": [255, 183, 77, 230],
        "Healthy": [27, 94, 32, 230],
    }

    plot_df = df.copy()
    plot_df["color"] = plot_df["health_category"].map(
        lambda x: health_colors.get(x, [30, 136, 229, 230])
    )

    layers = _build_realistic_field_layers(
        plot_df,
        color_values=[list(color) for color in plot_df["color"]],
        label_col="health_category",
    )

    return _build_deck(
        layers,
        lat,
        lon,
        zoom,
        pitch,
        bearing,
        {
            "html": (
                "<div style='font-family: Inter, sans-serif;'>"
                "<div style='font-size:15px; font-weight:700; color:#69F0AE; margin-bottom:6px;'>"
                "🌿 {health_category}</div>"
                "<div style='display:grid; grid-template-columns:auto 1fr; gap:3px 10px; font-size:12px;'>"
                "<span style='color:#A5D6A7;'>Score</span><span style='color:#fff;'>{HealthScore}</span>"
                "<span style='color:#A5D6A7;'>Crop</span><span style='color:#fff;'>{CropName}</span>"
                "<span style='color:#A5D6A7;'>NDVI</span><span style='color:#fff;'>{NDVI_mean}</span>"
                "</div></div>"
            ),
            "style": TOOLTIP_STYLE,
        },
        basemap,
    )


# ═══════════════════════════════════════════════════════════════════════════════
#  5) CANAL MANAGEMENT — flat irrigation priority field plots
# ═══════════════════════════════════════════════════════════════════════════════

def create_canal_map(
    df: pd.DataFrame,
    lat: float,
    lon: float,
    zoom: float = 10,
    pitch: float = 20,
    bearing: float = 0,
    basemap: str = DEFAULT_BASEMAP,
) -> pdk.Deck:
    """Render canal priority as flat field plots with irrigation focus colors."""
    plot_df = df.copy()

    zone_colors = {
        "Low": [13, 71, 161, 180],
        "Medium": [255, 193, 7, 210],
        "High": [229, 57, 53, 235],
    }

    plot_df["priority_zone"] = plot_df["priority_zone"].astype(str)
    plot_df["color"] = plot_df["priority_zone"].map(
        lambda z: zone_colors.get(z, [30, 136, 229, 180])
    )

    layers = _build_realistic_field_layers(
        plot_df,
        color_values=[list(color) for color in plot_df["color"]],
        label_col="priority_zone",
    )

    return _build_deck(
        layers,
        lat,
        lon,
        zoom,
        pitch,
        bearing,
        {
            "html": (
                "<div style='font-family: Inter, sans-serif;'>"
                "<div style='font-size:15px; font-weight:700; color:#4FC3F7; margin-bottom:6px;'>"
                "🚰 {priority_zone} Priority</div>"
                "<div style='display:grid; grid-template-columns:auto 1fr; gap:3px 10px; font-size:12px;'>"
                "<span style='color:#81D4FA;'>Score</span><span style='color:#fff;'>{priority_score}</span>"
                "<span style='color:#81D4FA;'>Crop</span><span style='color:#fff;'>{CropName}</span>"
                "<span style='color:#81D4FA;'>NDWI</span><span style='color:#fff;'>{NDWI_mean}</span>"
                "</div></div>"
            ),
            "style": TOOLTIP_STYLE,
        },
        basemap,
    )


# ═══════════════════════════════════════════════════════════════════════════════
#  6) PREDICTION MAP — flat predicted field plots
# ═══════════════════════════════════════════════════════════════════════════════

def create_prediction_map(
    df: pd.DataFrame,
    lat: float,
    lon: float,
    crop_col: str = "PredictedCrop",
    zoom: float = 10,
    pitch: float = 20,
    bearing: float = 0,
    basemap: str = DEFAULT_BASEMAP,
) -> pdk.Deck:
    """Render predictions as flat field plots using the predicted crop color."""
    plot_df = df.copy()
    if "Latitude" not in plot_df.columns or "Longitude" not in plot_df.columns:
        raise ValueError("Uploaded data must contain Latitude and Longitude columns for mapping.")

    plot_df["color"] = plot_df[crop_col].map(
        lambda c: CROP_COLORS.get(c, [30, 136, 229, 230])
    )

    layers = _build_realistic_field_layers(
        plot_df,
        color_values=[list(color) for color in plot_df["color"]],
        label_col=crop_col,
    )

    # Build tooltip fields dynamically
    fields = [crop_col, "Latitude", "Longitude"]
    if "Confidence" in plot_df.columns:
        fields.append("Confidence")

    tooltip_rows = "".join(
        f"<span style='color:#90CAF9;'>{f}</span><span style='color:#fff;'>{{{f}}}</span>"
        for f in fields
    )

    return _build_deck(
        layers,
        lat,
        lon,
        zoom,
        pitch,
        bearing,
        {
            "html": (
                "<div style='font-family: Inter, sans-serif;'>"
                "<div style='font-size:15px; font-weight:700; color:#CE93D8; margin-bottom:6px;'>"
                f"🧠 ML Prediction</div>"
                f"<div style='display:grid; grid-template-columns:auto 1fr; gap:3px 10px; font-size:12px;'>"
                f"{tooltip_rows}"
                "</div></div>"
            ),
            "style": TOOLTIP_STYLE,
        },
        basemap,
    )
