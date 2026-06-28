"""Matplotlib / Seaborn chart helpers for KRISHI_DRISHTI."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from utils.styling import PRIMARY, SECONDARY, SURFACE, TEXT


def _apply_mpl_theme():
    plt.style.use("dark_background")
    plt.rcParams.update({
        "figure.facecolor": PRIMARY,
        "axes.facecolor": SURFACE,
        "axes.edgecolor": SECONDARY,
        "axes.labelcolor": TEXT,
        "xtick.color": TEXT,
        "ytick.color": TEXT,
        "text.color": TEXT,
        "grid.color": "rgba(255,255,255,0.08)",
        "font.family": "sans-serif",
    })


def render_seaborn_heatmap(corr: pd.DataFrame, title: str = "Correlation Heatmap"):
    """Render correlation heatmap via Seaborn to Streamlit."""
    _apply_mpl_theme()
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="RdYlGn",
        center=0,
        linewidths=0.5,
        ax=ax,
        cbar_kws={"shrink": 0.8},
    )
    ax.set_title(title, fontsize=14, fontweight="bold", color=SECONDARY)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def render_feature_distribution(df: pd.DataFrame, column: str, bins: int = 30):
    """Render histogram + KDE for a numeric feature."""
    _apply_mpl_theme()
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.histplot(df[column].dropna(), bins=bins, kde=True, color=SECONDARY, ax=ax)
    ax.set_title(f"Distribution: {column}", fontweight="bold", color=SECONDARY)
    ax.set_xlabel(column)
    ax.set_ylabel("Count")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def render_monthly_trend(df: pd.DataFrame, value_col: str, title: str):
    """Line plot for monthly aggregated values."""
    if df.empty:
        return
    _apply_mpl_theme()
    fig, ax = plt.subplots(figsize=(10, 4))
    sns.lineplot(data=df, x="Month", y=value_col, marker="o", color="#4CAF50", ax=ax)
    ax.set_title(title, fontweight="bold", color=SECONDARY)
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
