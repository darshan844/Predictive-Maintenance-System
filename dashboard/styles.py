"""Global light-theme CSS for the enterprise dashboard."""

from __future__ import annotations

import streamlit as st


def load_css() -> None:
    """Inject production-grade light theme styles."""
    st.markdown(
        """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* ── App shell ── */
    .stApp, [data-testid="stAppViewContainer"],
    section[data-testid="stMain"], .main, .main .block-container {
        background-color: #F4F7FC !important;
        color: #1E293B !important;
        font-family: 'Inter', sans-serif !important;
    }

    .block-container {
        max-width: 1400px;
        padding: 1.25rem 2rem 2.5rem !important;
    }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background: #FFFFFF !important;
        border-right: 1px solid #E2E8F0 !important;
        box-shadow: 2px 0 12px rgba(15,23,42,0.04) !important;
    }

    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] label {
        color: #334155 !important;
    }

    section[data-testid="stSidebar"] .sidebar-section-title {
        font-size: 0.72rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.08em !important;
        text-transform: uppercase !important;
        color: #64748B !important;
        margin: 0 0 0.75rem 0 !important;
    }

    .sidebar-info-panel {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 0.85rem 1rem;
        margin: 0.5rem 0 1rem 0;
    }

    section[data-testid="stSidebar"] .sidebar-info-panel .sidebar-info-label {
        display: block;
        font-size: 0.65rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.07em !important;
        text-transform: uppercase !important;
        color: #94A3B8 !important;
        margin: 0 0 0.15rem 0 !important;
        line-height: 1.2 !important;
    }

    section[data-testid="stSidebar"] .sidebar-info-panel .sidebar-info-value {
        display: block;
        font-size: 0.88rem !important;
        font-weight: 600 !important;
        color: #1E293B !important;
        margin: 0 0 0.65rem 0 !important;
        line-height: 1.3 !important;
    }

    section[data-testid="stSidebar"] .sidebar-info-panel .sidebar-info-item:last-child .sidebar-info-value {
        margin-bottom: 0 !important;
    }

    .sidebar-status-block {
        margin-top: 0.85rem;
        padding-top: 0.85rem;
        border-top: 1px dashed #E2E8F0;
    }

    section[data-testid="stSidebar"] .sidebar-info-panel .sidebar-status-block .sidebar-info-label {
        margin-bottom: 0.45rem !important;
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    section[data-testid="stSidebar"] .nav-item {
        padding: 0.55rem 0.85rem;
        border-radius: 10px;
        margin-bottom: 0.25rem;
        font-weight: 500;
        font-size: 0.9rem;
        transition: all 0.2s ease;
    }

    section[data-testid="stSidebar"] .nav-item:hover {
        background: #EFF6FF;
        color: #2563EB !important;
    }

    .sidebar-logo-box {
        text-align: center;
        padding: 1rem 0 0.5rem;
    }

    .sidebar-logo-icon { font-size: 2rem; }
    .sidebar-brand-name {
        font-size: 1.05rem;
        font-weight: 700;
        color: #1E293B !important;
        margin: 0.35rem 0 0;
    }

    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: #ECFDF5;
        color: #16A34A !important;
        border: 1px solid #BBF7D0;
        border-radius: 999px;
        padding: 0.35rem 0.85rem;
        font-size: 0.8rem;
        font-weight: 600;
    }

    .status-badge-offline {
        background: #FEF2F2;
        color: #DC2626 !important;
        border-color: #FECACA;
    }

    .status-dot {
        width: 8px; height: 8px;
        border-radius: 50%;
        background: #22C55E;
        animation: pulse 2s infinite;
    }

    /* ── Header ── */
    .page-header {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 20px rgba(15,23,42,0.06);
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 1rem;
    }

    .page-header h1 {
        font-size: 1.65rem;
        font-weight: 800;
        color: #0F172A !important;
        margin: 0 0 0.35rem 0;
        letter-spacing: -0.02em;
    }

    .page-header .subtitle {
        font-size: 0.95rem;
        color: #64748B !important;
        margin: 0;
    }

    .header-status {
        text-align: right;
    }

    .header-online {
        color: #22C55E !important;
        font-weight: 600;
        font-size: 0.9rem;
    }

    .header-time {
        color: #94A3B8 !important;
        font-size: 0.8rem;
        margin-top: 0.2rem;
    }

    /* ── KPI cards ── */
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        padding: 1.25rem 1.35rem;
        box-shadow: 0 4px 16px rgba(15,23,42,0.06);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
        height: 100%;
        animation: fadeUp 0.5s ease forwards;
    }

    .kpi-card:hover {
        transform: translateY(-4px) scale(1.01);
        box-shadow: 0 12px 28px rgba(37,99,235,0.12);
    }

    .kpi-icon {
        font-size: 1.5rem;
        width: 44px; height: 44px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 0.75rem;
    }

    .kpi-icon-blue  { background: #EFF6FF; }
    .kpi-icon-green { background: #ECFDF5; }
    .kpi-icon-amber { background: #FFFBEB; }
    .kpi-icon-purple { background: #F5F3FF; }

    .kpi-label {
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #64748B !important;
        margin-bottom: 0.3rem;
    }

    .kpi-value {
        font-size: 1.65rem;
        font-weight: 800;
        color: #0F172A !important;
        line-height: 1.2;
    }

    /* ── Section cards ── */
    .section-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.25rem;
        box-shadow: 0 4px 16px rgba(15,23,42,0.05);
        animation: fadeUp 0.55s ease forwards;
    }

    .section-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #0F172A !important;
        margin: 0 0 1rem 0;
    }

    .section-subtitle {
        font-size: 0.85rem;
        color: #64748B !important;
        margin: -0.5rem 0 1rem 0;
    }

    /* ── Recommendation boxes ── */
    .rec-box {
        border-radius: 12px;
        padding: 1rem 1.25rem;
        margin-top: 0.75rem;
        font-size: 0.9rem;
        font-weight: 500;
    }

    .rec-healthy  { background: #ECFDF5; border: 1px solid #BBF7D0; color: #166534 !important; }
    .rec-warning  { background: #FFFBEB; border: 1px solid #FDE68A; color: #92400E !important; }
    .rec-critical { background: #FEF2F2; border: 1px solid #FECACA; color: #991B1B !important; }
    .rec-neutral  { background: #F8FAFC; border: 1px solid #E2E8F0; color: #475569 !important; }

    /* ── Inputs ── */
    [data-testid="stNumberInput"] label p,
    [data-testid="stWidgetLabel"] p {
        color: #475569 !important;
        font-weight: 500 !important;
        font-size: 0.88rem !important;
    }

    [data-testid="stNumberInput"] > div > div {
        background: #F8FAFC !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 10px !important;
    }

    [data-testid="stNumberInput"] input {
        color: #1E293B !important;
        background: transparent !important;
    }

    /* ── Form panel ── */
    [data-testid="stForm"] {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
    }

    /* ── Buttons ── */
    .stButton > button,
    [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #2563EB, #1D4ED8) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        padding: 0.75rem 1.5rem !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        box-shadow: 0 4px 14px rgba(37,99,235,0.35) !important;
    }

    .stButton > button:hover,
    [data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 22px rgba(37,99,235,0.45) !important;
    }

    /* ── Progress ── */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #22C55E, #2563EB) !important;
        border-radius: 999px !important;
    }

    .stProgress > div > div > div {
        background: #E2E8F0 !important;
        border-radius: 999px !important;
    }

    /* ── Metrics & tables ── */
    [data-testid="stMetric"] {
        background: #F8FAFC !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 12px !important;
        padding: 0.85rem 1rem !important;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #E2E8F0 !important;
        border-radius: 12px !important;
        overflow: hidden;
    }

    /* ── Animations ── */
    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(12px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    .fade-in { animation: fadeUp 0.5s ease forwards; }

    hr {
        border: none !important;
        height: 1px !important;
        background: #E2E8F0 !important;
        margin: 1rem 0 !important;
    }

    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
  header[data-testid="stHeader"] { background: transparent !important; }

    @media (max-width: 768px) {
        .block-container { padding: 1rem !important; }
        .page-header { padding: 1rem; }
        .kpi-value { font-size: 1.35rem; }
    }
    </style>
    """,
        unsafe_allow_html=True,
    )
