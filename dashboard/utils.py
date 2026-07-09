"""Shared helpers for the Predictive Maintenance dashboard."""

from __future__ import annotations

from typing import Any

import requests

API_BASE = "http://127.0.0.1:8000"
API_PREDICT_URL = f"{API_BASE}/predict"


def check_api_health(timeout: int = 3) -> tuple[bool, str]:
    """Return whether the FastAPI backend is reachable."""
    try:
        response = requests.get(f"{API_BASE}/", timeout=timeout)
        if response.status_code == 200:
            return True, "Online"
        return False, f"HTTP {response.status_code}"
    except requests.RequestException as exc:
        return False, str(exc)


def predict_rul(sensor_values: dict[str, float], timeout: int = 15) -> dict[str, Any]:
    """Call the FastAPI prediction endpoint and return the JSON response."""
    response = requests.post(API_PREDICT_URL, json=sensor_values, timeout=timeout)
    response.raise_for_status()
    return response.json()


def get_machine_status(rul: float) -> tuple[str, str]:
    """Return display label and accent key for a given RUL value."""
    if rul > 120:
        return "HEALTHY", "healthy"
    if rul > 60:
        return "WARNING", "warning"
    return "CRITICAL", "critical"


def get_recommendation(rul: float) -> tuple[str, str]:
    """Return alert level and recommendation text for a given RUL."""
    if rul > 120:
        return (
            "success",
            "Machine is operating normally. Continue regular monitoring.",
        )
    if rul > 60:
        return (
            "warning",
            "Preventive maintenance is recommended soon. Schedule maintenance.",
        )
    return (
        "error",
        "Immediate maintenance required. Stop operation and inspect the machine.",
    )
