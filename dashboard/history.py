"""Prediction history management and display."""

from __future__ import annotations

from datetime import datetime
from typing import Any

import pandas as pd
import streamlit as st

from cards import compute_health_score
from utils import get_machine_status, get_recommendation


def init_history() -> None:
    """Initialize prediction history in session state."""
    if "prediction_history" not in st.session_state:
        st.session_state.prediction_history: list[dict[str, Any]] = []


def add_history_record(
    rul: float,
    sensors: dict[str, float],
) -> None:
    """Append a new prediction record (newest first)."""
    init_history()
    status_label, _ = get_machine_status(rul)
    _, recommendation = get_recommendation(rul)
    health = compute_health_score(rul)

    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "prediction": f"{rul:.2f}",
        "rul": rul,
        "status": status_label.title(),
        "health_score": f"{health:.0f}%",
        "health_pct": health,
        "recommendation": recommendation,
        "sensors": sensors.copy(),
    }
    st.session_state.prediction_history.insert(0, record)


def clear_history() -> None:
    """Clear all prediction history."""
    st.session_state.prediction_history = []


def render_history_table() -> None:
    """Render prediction history as a sortable dataframe."""
    init_history()
    history = st.session_state.prediction_history

    st.markdown(
        '<div class="section-card fade-in">',
        unsafe_allow_html=True,
    )
    st.markdown('<p class="section-title">📈 Prediction History</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="section-subtitle">Newest predictions appear at the top.</p>',
        unsafe_allow_html=True,
    )

    col_a, col_b = st.columns([4, 1])
    with col_b:
        if st.button("🗑 Clear History", use_container_width=True):
            clear_history()
            st.rerun()

    if not history:
        st.info("No predictions yet. Run a prediction to populate history.")
    else:
        df = pd.DataFrame(
            [
                {
                    "Timestamp": r["timestamp"],
                    "Prediction": r["prediction"],
                    "Status": r["status"],
                    "Health Score": r["health_score"],
                    "Recommendation": r["recommendation"],
                }
                for r in history
            ]
        )
        st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("</div>", unsafe_allow_html=True)


def get_history() -> list[dict[str, Any]]:
    """Return the current prediction history list."""
    init_history()
    return st.session_state.prediction_history
