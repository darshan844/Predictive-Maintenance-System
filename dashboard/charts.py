"""Plotly chart components for the dashboard."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# Brand colours
PRIMARY = "#2563EB"
HEALTHY = "#22C55E"
WARNING = "#F59E0B"
CRITICAL = "#EF4444"


def render_rul_gauge(rul: float | None) -> None:
    """Render a large Plotly gauge for Remaining Useful Life."""
    value = float(rul) if rul is not None else 0.0

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            title={"text": "Remaining Useful Life", "font": {"size": 22, "color": "#1E293B"}},
            number={"suffix": " Cycles", "font": {"size": 36, "color": "#0F172A"}},
            gauge={
                "axis": {"range": [0, 150], "tickcolor": "#94A3B8"},
                "bar": {"color": PRIMARY, "thickness": 0.28},
                "bgcolor": "#F1F5F9",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 60], "color": "#FEE2E2"},
                    {"range": [60, 120], "color": "#FEF3C7"},
                    {"range": [120, 150], "color": "#DCFCE7"},
                ],
                "threshold": {
                    "line": {"color": CRITICAL, "width": 3},
                    "thickness": 0.8,
                    "value": value,
                },
            },
        )
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=320,
        margin=dict(l=30, r=30, t=60, b=20),
        font={"family": "Inter, sans-serif"},
    )

    st.plotly_chart(fig, use_container_width=True)


def render_sensor_line_chart(sensors: dict[str, float] | None) -> None:
    """Render a live sensor line chart."""
    labels = ["Sensor 1", "Sensor 2", "Sensor 3", "Sensor 4", "Sensor 5"]
    keys = ["sensor_1", "sensor_2", "sensor_3", "sensor_4", "sensor_5"]

    if sensors:
        values = [sensors.get(k, 0.0) for k in keys]
    else:
        values = [0.03, 0.03, 0.02, 0.01, 0.00]

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=labels,
            y=values,
            mode="lines+markers",
            name="Sensor Readings",
            line={"color": PRIMARY, "width": 3},
            marker={"size": 10, "color": PRIMARY},
            fill="tozeroy",
            fillcolor="rgba(37,99,235,0.08)",
        )
    )

    fig.update_layout(
        title={"text": "Live Sensor Visualization", "font": {"size": 16, "color": "#1E293B"}},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=380,
        margin=dict(l=20, r=20, t=50, b=40),
        xaxis={"gridcolor": "#E2E8F0", "title": ""},
        yaxis={"gridcolor": "#E2E8F0", "title": "Reading"},
        font={"family": "Inter, sans-serif"},
        showlegend=False,
    )

    st.plotly_chart(fig, use_container_width=True)


def render_rul_trend(history: list[dict]) -> go.Figure:
    """Build RUL trend line chart from prediction history."""
    if not history:
        df = pd.DataFrame({"Prediction": [0], "Index": [0]})
        y_col = "Prediction"
    else:
        df = pd.DataFrame(history).sort_values("timestamp")
        df["Index"] = range(len(df))
        y_col = "rul"

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["Index"],
            y=df[y_col] if y_col in df.columns else df.get("Prediction", [0]),
            mode="lines+markers",
            line={"color": PRIMARY, "width": 2.5},
            marker={"size": 7},
            name="RUL Trend",
        )
    )
    fig.update_layout(
        title="RUL Trend",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=300,
        margin=dict(l=20, r=20, t=40, b=30),
        xaxis={"title": "Prediction #", "gridcolor": "#E2E8F0"},
        yaxis={"title": "RUL (cycles)", "gridcolor": "#E2E8F0"},
        font={"family": "Inter, sans-serif"},
    )
    return fig


def render_health_trend(history: list[dict]) -> go.Figure:
    """Build health score trend chart from prediction history."""
    if not history:
        df = pd.DataFrame({"health_pct": [0], "Index": [0]})
    else:
        df = pd.DataFrame(history).sort_values("timestamp")
        df["Index"] = range(len(df))

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["Index"],
            y=df["health_pct"],
            mode="lines+markers",
            line={"color": HEALTHY, "width": 2.5},
            marker={"size": 7},
            fill="tozeroy",
            fillcolor="rgba(34,197,94,0.1)",
            name="Health Score",
        )
    )
    fig.update_layout(
        title="Health Score Trend",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=300,
        margin=dict(l=20, r=20, t=40, b=30),
        xaxis={"title": "Prediction #", "gridcolor": "#E2E8F0"},
        yaxis={"title": "Health %", "gridcolor": "#E2E8F0", "range": [0, 100]},
        font={"family": "Inter, sans-serif"},
    )
    return fig


def render_sensor_comparison(sensors: dict[str, float] | None) -> go.Figure:
    """Bar chart comparing current sensor values."""
    labels = ["S1", "S2", "S3", "S4", "S5"]
    keys = ["sensor_1", "sensor_2", "sensor_3", "sensor_4", "sensor_5"]
    values = [sensors.get(k, 0.0) for k in keys] if sensors else [0.03, 0.03, 0.02, 0.01, 0.0]

    colors = [PRIMARY, "#3B82F6", "#60A5FA", "#93C5FD", "#BFDBFE"]

    fig = go.Figure(
        go.Bar(x=labels, y=values, marker_color=colors, text=[f"{v:.4f}" for v in values], textposition="outside")
    )
    fig.update_layout(
        title="Sensor Comparison",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=300,
        margin=dict(l=20, r=20, t=40, b=30),
        xaxis={"gridcolor": "#E2E8F0"},
        yaxis={"gridcolor": "#E2E8F0", "title": "Value"},
        font={"family": "Inter, sans-serif"},
    )
    return fig


def render_feature_importance(sensors: dict[str, float] | None) -> go.Figure:
    """Bar chart showing relative sensor contribution (display proxy)."""
    labels = ["Sensor 1", "Sensor 2", "Sensor 3", "Sensor 4", "Sensor 5"]
    keys = ["sensor_1", "sensor_2", "sensor_3", "sensor_4", "sensor_5"]
    raw = [abs(sensors.get(k, 0.0)) for k in keys] if sensors else [0.03, 0.03, 0.02, 0.01, 0.0]
    total = sum(raw) or 1.0
    importance = [v / total * 100 for v in raw]

    fig = go.Figure(
        go.Bar(
            x=importance,
            y=labels,
            orientation="h",
            marker_color=WARNING,
            text=[f"{v:.1f}%" for v in importance],
            textposition="outside",
        )
    )
    fig.update_layout(
        title="Feature Importance (Sensor Contribution)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=300,
        margin=dict(l=20, r=20, t=40, b=30),
        xaxis={"title": "Relative %", "gridcolor": "#E2E8F0"},
        yaxis={"gridcolor": "#E2E8F0"},
        font={"family": "Inter, sans-serif"},
    )
    return fig
