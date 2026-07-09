"""Analytics section with Plotly charts."""

from __future__ import annotations

import streamlit as st

from charts import (
    render_feature_importance,
    render_health_trend,
    render_rul_trend,
    render_sensor_comparison,
)
from history import get_history


def render_analytics_section(last_sensors: dict[str, float] | None) -> None:
    """Render the analytics row with trend and comparison charts."""
    history = get_history()

    st.markdown(
        '<div class="section-card fade-in">',
        unsafe_allow_html=True,
    )
    st.markdown('<p class="section-title">📊 Analytics</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="section-subtitle">Trend analysis and sensor insights from prediction history.</p>',
        unsafe_allow_html=True,
    )

    row1_c1, row1_c2 = st.columns(2)
    with row1_c1:
        st.plotly_chart(render_rul_trend(history), use_container_width=True)
    with row1_c2:
        st.plotly_chart(render_health_trend(history), use_container_width=True)

    row2_c1, row2_c2 = st.columns(2)
    with row2_c1:
        st.plotly_chart(render_sensor_comparison(last_sensors), use_container_width=True)
    with row2_c2:
        st.plotly_chart(render_feature_importance(last_sensors), use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)


def render_about_section() -> None:
    """Render about information."""
    st.markdown('<div class="section-card fade-in">', unsafe_allow_html=True)
    st.markdown('<p class="section-title">ℹ About</p>', unsafe_allow_html=True)
    st.markdown(
        """
        **AI Predictive Maintenance Platform** predicts Remaining Useful Life (RUL)
        of industrial equipment using NASA C-MAPSS sensor data and an XGBoost model.

        - **Backend:** FastAPI + XGBoost
        - **Frontend:** Streamlit + Plotly
        - **Developer:** Darshan Deshmukh
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)


def render_settings_section() -> None:
    """Render settings placeholder."""
    st.markdown('<div class="section-card fade-in">', unsafe_allow_html=True)
    st.markdown('<p class="section-title">⚙ Settings</p>', unsafe_allow_html=True)
    st.markdown("Dashboard configuration and preferences will appear here.")
    st.markdown("</div>", unsafe_allow_html=True)
