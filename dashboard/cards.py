"""KPI cards and header components."""

from __future__ import annotations

from datetime import datetime

import streamlit as st


def render_header(is_online: bool) -> None:
    """Render the main page header with title, subtitle, and status."""
    now = datetime.now().strftime("%A, %d %B %Y  ·  %H:%M:%S")
    status_html = (
        '<div class="header-online">🟢 System Online</div>'
        if is_online
        else '<div style="color:#EF4444;font-weight:600;">🔴 System Offline</div>'
    )
    st.markdown(
        f"""
        <div class="page-header fade-in">
            <div>
                <h1>🚀 AI Predictive Maintenance Platform</h1>
                <p class="subtitle">Industrial Equipment Health Monitoring Dashboard</p>
            </div>
            <div class="header-status">
                {status_html}
                <div class="header-time">🕐 {now}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _kpi_card(icon: str, icon_class: str, label: str, value: str) -> str:
    return f"""
    <div class="kpi-card">
        <div class="kpi-icon {icon_class}">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """


def compute_health_score(rul: float | None) -> float:
    """Derive health score percentage from RUL (display only)."""
    if rul is None:
        return 0.0
    return min(rul / 150.0, 1.0) * 100.0


def compute_confidence(rul: float | None) -> float:
    """Derive display confidence from RUL tier (display only)."""
    if rul is None:
        return 0.0
    if rul > 120:
        return 98.0
    if rul > 60:
        return 85.0
    return 72.0


def render_kpi_row(
    rul: float | None,
    status_label: str,
) -> tuple[float, float]:
    """Render four KPI cards; return health score and confidence."""
    if rul is not None:
        rul_display = f"{rul:.0f} Cycles"
        health = compute_health_score(rul)
        confidence = compute_confidence(rul)
        health_display = f"{health:.0f}%"
        conf_display = f"{confidence:.0f}%"
    else:
        rul_display = "-- Cycles"
        health_display = "--"
        conf_display = "--"
        health = 0.0
        confidence = 0.0

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(
            _kpi_card("📊", "kpi-icon-blue", "Remaining Useful Life", rul_display),
            unsafe_allow_html=True,
        )
    with c2:
        icon = "🟢" if status_label == "HEALTHY" else "🟡" if status_label == "WARNING" else "🔴"
        if status_label == "Waiting...":
            icon = "⏳"
        display_status = status_label.title() if status_label != "Waiting..." else "Waiting..."
        st.markdown(
            _kpi_card(icon, "kpi-icon-green", "Machine Status", display_status),
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            _kpi_card("🩺", "kpi-icon-amber", "Health Score", health_display),
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            _kpi_card("🤖", "kpi-icon-purple", "Prediction Confidence", conf_display),
            unsafe_allow_html=True,
        )

    return health, confidence
