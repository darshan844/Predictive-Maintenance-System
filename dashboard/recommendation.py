"""Maintenance recommendation UI components."""

from __future__ import annotations

import streamlit as st

from utils import get_recommendation


def render_recommendation_box(rul: float | None) -> None:
    """Render a styled recommendation card based on RUL."""
    if rul is None:
        st.markdown(
            """
            <div class="rec-box rec-neutral">
                <strong>ℹ Awaiting Prediction</strong><br>
                Enter sensor values and click Predict to receive maintenance guidance.
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    alert_level, message = get_recommendation(rul)

    if alert_level == "success":
        title = "✅ Machine is Healthy"
        css_class = "rec-healthy"
        action = "Continue monitoring"
    elif alert_level == "warning":
        title = "⚠ Maintenance Recommended"
        css_class = "rec-warning"
        action = "Schedule preventive maintenance"
    else:
        title = "🚨 Critical Failure Risk"
        css_class = "rec-critical"
        action = "Immediate inspection required"

    st.markdown(
        f"""
        <div class="rec-box {css_class}">
            <strong>{title}</strong><br>
            {message}<br>
            <em style="opacity:0.85;">Action: {action}</em>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_health_section(rul: float | None, health_pct: float) -> None:
    """Render machine health progress bar and recommendation."""
    st.markdown(
        '<div class="section-card fade-in">',
        unsafe_allow_html=True,
    )
    st.markdown('<p class="section-title">🩺 Machine Health</p>', unsafe_allow_html=True)

    if rul is not None:
        progress = min(health_pct / 100.0, 1.0)
        st.progress(progress)
        st.caption(f"Health: **{health_pct:.1f}%**  ·  RUL threshold: 150 cycles")
    else:
        st.progress(0)
        st.caption("Health: **--**  ·  Awaiting prediction")

    render_recommendation_box(rul)
    st.markdown("</div>", unsafe_allow_html=True)
