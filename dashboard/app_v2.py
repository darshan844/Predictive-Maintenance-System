"""
AI Predictive Maintenance Platform — main dashboard entry point.

Orchestrates UI modules. Prediction logic is delegated to utils.predict_rul
without modification.
"""

from __future__ import annotations

import streamlit as st

from analytics import render_about_section, render_analytics_section, render_settings_section
from cards import render_header, render_kpi_row
from charts import render_rul_gauge, render_sensor_line_chart
from history import add_history_record, init_history, render_history_table
from recommendation import render_health_section
from pm_sidebar import render_sidebar
from styles import load_css
from utils import get_machine_status, predict_rul

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Predictive Maintenance Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()
init_history()

# ── Session state ────────────────────────────────────────────────────────────
if "prediction" not in st.session_state:
    st.session_state.prediction = None
if "api_error" not in st.session_state:
    st.session_state.api_error = None
if "last_sensors" not in st.session_state:
    st.session_state.last_sensors = None

# ── Sidebar ──────────────────────────────────────────────────────────────────
sidebar = render_sidebar()
is_online = sidebar["is_online"]
page = sidebar["page"]

# ── Header ───────────────────────────────────────────────────────────────────
render_header(is_online)

# ── Derive current prediction values ─────────────────────────────────────────
prediction = st.session_state.prediction
rul: float | None = None
status_label = "Waiting..."

if prediction and "Predicted_RUL" in prediction:
    rul = float(prediction["Predicted_RUL"])
    status_label, _ = get_machine_status(rul)

# ── ROW 1: KPI Cards ─────────────────────────────────────────────────────────
if page in ("🏠 Dashboard", "📊 Analytics", "📈 Prediction History"):
    health_pct, _ = render_kpi_row(rul, status_label)

# ── ROW 2: RUL Gauge ─────────────────────────────────────────────────────────
if page == "🏠 Dashboard":
    st.markdown('<div class="section-card fade-in">', unsafe_allow_html=True)
    render_rul_gauge(rul)
    st.markdown("</div>", unsafe_allow_html=True)

# ── ROW 3: Sensor Inputs + Live Chart ─────────────────────────────────────────
if page == "🏠 Dashboard":
    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.markdown('<div class="section-card fade-in">', unsafe_allow_html=True)
        st.markdown('<p class="section-title">📡 Sensor Inputs</p>', unsafe_allow_html=True)
        st.markdown(
            '<p class="section-subtitle">Enter live sensor readings from the equipment unit.</p>',
            unsafe_allow_html=True,
        )

        with st.form("prediction_form", clear_on_submit=False):
            s1 = st.number_input("Sensor 1", value=0.03, format="%.4f", step=0.001)
            s2 = st.number_input("Sensor 2", value=0.03, format="%.4f", step=0.001)
            s3 = st.number_input("Sensor 3", value=0.02, format="%.4f", step=0.001)
            s4 = st.number_input("Sensor 4", value=0.01, format="%.4f", step=0.001)
            s5 = st.number_input("Sensor 5", value=0.00, format="%.4f", step=0.001)

            submitted = st.form_submit_button(
                "🚀  Predict Remaining Useful Life",
                type="primary",
                use_container_width=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="section-card fade-in">', unsafe_allow_html=True)
        render_sensor_line_chart(st.session_state.last_sensors)
        st.markdown("</div>", unsafe_allow_html=True)

    # ── Handle prediction (unchanged API integration) ────────────────────────
    if submitted:
        payload = {
            "sensor_1": s1,
            "sensor_2": s2,
            "sensor_3": s3,
            "sensor_4": s4,
            "sensor_5": s5,
        }
        st.session_state.last_sensors = payload

        if not is_online:
            st.session_state.prediction = None
            st.session_state.api_error = (
                "FastAPI backend is offline. Start it with:\n"
                "uvicorn api.app:app --reload --port 8000"
            )
        else:
            try:
                with st.spinner("Running AI prediction model..."):
                    result = predict_rul(payload)

                if "Predicted_RUL" in result:
                    st.session_state.prediction = result
                    st.session_state.api_error = None
                    add_history_record(float(result["Predicted_RUL"]), payload)
                    st.rerun()
                else:
                    st.session_state.prediction = None
                    st.session_state.api_error = f"Unexpected API response: {result}"

            except Exception as exc:
                st.session_state.prediction = None
                st.session_state.api_error = str(exc)

# ── Errors ───────────────────────────────────────────────────────────────────
if st.session_state.api_error:
    st.error("Prediction Failed")
    st.code(st.session_state.api_error)

# Refresh after potential update
prediction = st.session_state.prediction
if prediction and "Predicted_RUL" in prediction:
    rul = float(prediction["Predicted_RUL"])
    status_label, _ = get_machine_status(rul)
    health_pct = min(rul / 150.0, 1.0) * 100.0
else:
    rul = None
    health_pct = 0.0

# ── ROW 4: Machine Health ────────────────────────────────────────────────────
if page == "🏠 Dashboard":
    render_health_section(rul, health_pct)

# ── ROW 5: Prediction History ───────────────────────────────────────────────
if page in ("🏠 Dashboard", "📈 Prediction History"):
    render_history_table()

# ── ROW 6: Analytics ────────────────────────────────────────────────────────
if page in ("🏠 Dashboard", "📊 Analytics"):
    render_analytics_section(st.session_state.last_sensors)

# ── Other pages ──────────────────────────────────────────────────────────────
if page == "⚙ Settings":
    render_settings_section()
if page == "ℹ About":
    render_about_section()

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div style="text-align:center;padding:1.5rem 0 0.5rem;color:#94A3B8;font-size:0.78rem;">
        Predictive Maintenance Platform &middot;
        Python &middot; FastAPI &middot; XGBoost &middot; Streamlit &middot; Plotly &middot; v1.0
    </div>
    """,
    unsafe_allow_html=True,
)
