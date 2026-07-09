"""Professional sidebar for the Predictive Maintenance dashboard."""

from __future__ import annotations

import streamlit as st

from utils import check_api_health

NAV_ITEMS = [
    "🏠 Dashboard",
    "📊 Analytics",
    "📈 Prediction History",
    "⚙ Settings",
    "ℹ About",
]

PROJECT_INFO = [
    ("🤖 Model", "XGBoost"),
    ("📂 Dataset", "NASA C-MAPSS"),
    ("⚡ Backend", "FastAPI"),
    ("🖥 Frontend", "Streamlit"),
    ("👤 Developer", "Darshan Deshmukh"),
]


def _build_info_panel(is_online: bool) -> str:
    """Build HTML for the project information card."""
    rows = "".join(
        f"""
        <div class="sidebar-info-item">
            <span class="sidebar-info-label">{label}</span>
            <span class="sidebar-info-value">{value}</span>
        </div>
        """
        for label, value in PROJECT_INFO
    )

    if is_online:
        status_html = """
        <div class="status-badge">
            <span class="status-dot"></span> Online
        </div>
        """
    else:
        status_html = """
        <div class="status-badge status-badge-offline">Offline</div>
        """

    return f"""
    <div class="sidebar-info-panel">
        <p class="sidebar-section-title">Project Information</p>
        {rows}
        <div class="sidebar-status-block">
            <span class="sidebar-info-label">🟢 System Status</span>
            {status_html}
        </div>
    </div>
    """


def render_sidebar() -> dict:
    """Render sidebar and return navigation + backend status."""
    is_online, status_msg = check_api_health()

    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-logo-box fade-in">
                <div class="sidebar-logo-icon">🚀</div>
                <p class="sidebar-brand-name">Predictive Maintenance</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<p class="sidebar-section-title">Navigation</p>', unsafe_allow_html=True)
        page = st.radio("Navigation", NAV_ITEMS, label_visibility="collapsed")

        st.markdown(_build_info_panel(is_online), unsafe_allow_html=True)

        if not is_online:
            st.caption(f"⚠ {status_msg}")

    return {"page": page, "is_online": is_online, "status_msg": status_msg}
