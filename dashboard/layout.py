"""Layout components for the Predictive Maintenance dashboard."""

from __future__ import annotations

import streamlit as st


def render_header() -> None:
    """Render the enterprise-style dashboard header."""
    st.markdown(
        """
        <div class="app-header fade">
            <div class="header-accent"></div>
            <div class="header-badge">AI &middot; INDUSTRIAL IoT</div>
            <h1 class="header-title">Predictive Maintenance Platform</h1>
            <p class="header-subtitle">
                AI-powered equipment health monitoring and Remaining Useful Life
                (RUL) forecasting for mission-critical industrial assets.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_title(title: str, icon: str = "", subtitle: str = "") -> None:
    """Render a consistent section heading with optional subtitle."""
    icon_html = f"{icon} " if icon else ""
    subtitle_html = (
        f'<p class="section-subtitle">{subtitle}</p>' if subtitle else ""
    )
    st.markdown(
        f"""
        <div class="section-header fade">
            <h2 class="section-title">{icon_html}{title}</h2>
            {subtitle_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(title: str, value: str, accent: str = "") -> str:
    """Return HTML for a glassmorphism KPI card."""
    accent_class = f" metric-card--{accent}" if accent else ""
    return f"""
    <div class="metric-card{accent_class} fade">
        <div class="metric-title">{title}</div>
        <div class="metric-value">{value}</div>
    </div>
    """


def render_result_banner(rul: float) -> None:
    """Render a prominent prediction success banner."""
    st.markdown(
        f"""
        <div class="result-banner fade">
            Predicted Remaining Useful Life:
            <strong>{rul:.2f} cycles</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    """Render the dashboard footer."""
    st.markdown(
        """
        <div class="app-footer fade">
            <span>Predictive Maintenance Platform</span>
            &nbsp;&middot;&nbsp;
            Python &middot; FastAPI &middot; XGBoost &middot; Streamlit &middot; Plotly
            &nbsp;&middot;&nbsp; v1.0
        </div>
        """,
        unsafe_allow_html=True,
    )
