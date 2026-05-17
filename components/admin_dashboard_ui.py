from __future__ import annotations

import os
import sys
import html
from typing import Any, Dict, List

import pandas as pd
import streamlit as st


def _ensure_plotly_importable() -> None:
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    venv_site_packages = os.path.join(
        project_root,
        "venv",
        "Lib",
        "site-packages",
    )

    if os.path.isdir(venv_site_packages) and venv_site_packages not in sys.path:
        sys.path.append(venv_site_packages)


try:
    import plotly.express as px
    import plotly.graph_objects as go
except ModuleNotFoundError:
    _ensure_plotly_importable()
    import plotly.express as px
    import plotly.graph_objects as go


COLORWAY = ["#16a34a", "#2563eb", "#f59e0b", "#ef4444", "#14b8a6", "#7c3aed"]


def inject_admin_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=DM+Sans:wght@400;500;600;700&display=swap');

        *, *::before, *::after {
            box-sizing: border-box;
        }

        :root {
            --admin-green-900: #14532d;
            --admin-green-800: #166534;
            --admin-green-700: #15803d;
            --admin-green-600: #16a34a;
            --admin-green-500: #22c55e;
            --admin-green-100: #dcfce7;
            --admin-green-50: #f0fdf4;
            --admin-amber: #f59e0b;
            --admin-blue: #2563eb;
            --admin-red: #ef4444;
            --admin-teal: #14b8a6;
            --admin-ink: #172033;
            --admin-muted: #64748b;
            --admin-line: rgba(22, 163, 74, 0.18);
            --admin-shadow: 0 14px 35px rgba(21, 128, 61, 0.12);
        }

        [data-testid="stSidebarNav"] {
            display: none;
        }

        .stApp {
            background:
                linear-gradient(135deg, #f0fdf4 0%, #f6f9f7 48%, #fff8e1 100%) !important;
            color: var(--admin-ink);
            font-family: 'DM Sans', sans-serif !important;
        }

        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            background: transparent !important;
        }

        [data-testid="stHeader"] {
            background: transparent !important;
        }

        [data-testid="block-container"] {
            max-width: 1320px !important;
            padding: 2rem 2.5rem 4rem !important;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #ffffff 0%, #f0fdf4 100%) !important;
            border-right: 1px solid var(--admin-line);
            box-shadow: 8px 0 24px rgba(21, 128, 61, 0.06);
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: var(--admin-green-900) !important;
            font-family: 'Outfit', sans-serif !important;
        }

        [data-testid="stSidebar"] [role="radiogroup"] label {
            background: #ffffff;
            border: 1px solid rgba(22, 163, 74, 0.18);
            border-radius: 14px;
            margin: 0.45rem 0;
            padding: 0.55rem 0.7rem;
            transition: all 0.2s ease;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
        }

        [data-testid="stSidebar"] [role="radiogroup"] label:hover {
            border-color: rgba(22, 163, 74, 0.42);
            transform: translateX(3px);
        }

        [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
            background: linear-gradient(135deg, #dcfce7, #ffffff);
            border-color: rgba(22, 163, 74, 0.55);
            box-shadow: 0 8px 18px rgba(22, 163, 74, 0.12);
        }

        [data-testid="stSidebar"] .stButton > button,
        .stButton > button {
            border: none !important;
            border-radius: 12px !important;
            background: linear-gradient(135deg, var(--admin-green-700), var(--admin-green-500)) !important;
            color: #ffffff !important;
            font-weight: 700 !important;
            padding: 0.7rem 1rem !important;
            box-shadow: 0 8px 20px rgba(22, 163, 74, 0.24) !important;
            transition: all 0.2s ease !important;
        }

        [data-testid="stSidebar"] .stButton > button:hover,
        .stButton > button:hover {
            transform: translateY(-1px) !important;
            box-shadow: 0 12px 26px rgba(22, 163, 74, 0.32) !important;
        }

        .admin-header {
            position: relative;
            overflow: hidden;
            background: linear-gradient(135deg, #0f6b32 0%, #16a34a 58%, #22c55e 100%);
            color: #ffffff;
            padding: 34px 38px;
            border-radius: 22px;
            margin-bottom: 24px;
            box-shadow: 0 18px 45px rgba(22, 163, 74, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.22);
        }

        .admin-header::before {
            content: '';
            position: absolute;
            inset: 0;
            background:
                linear-gradient(120deg, transparent 0%, rgba(255, 255, 255, 0.12) 48%, transparent 49%),
                linear-gradient(90deg, rgba(255, 255, 255, 0.06), transparent);
            pointer-events: none;
        }

        .admin-header-content {
            position: relative;
            z-index: 1;
            display: flex;
            align-items: flex-end;
            justify-content: space-between;
            gap: 24px;
        }

        .admin-kicker {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.26);
            border-radius: 999px;
            padding: 6px 12px;
            color: rgba(255, 255, 255, 0.92);
            font-size: 12px;
            font-weight: 800;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            margin-bottom: 12px;
        }

        .admin-header h1 {
            color: #ffffff !important;
            font-family: 'Outfit', sans-serif !important;
            font-size: 2.55rem !important;
            line-height: 1.08 !important;
            margin: 0 !important;
            letter-spacing: 0 !important;
            font-weight: 800 !important;
        }

        .admin-header p {
            max-width: 720px;
            margin: 12px 0 0 0;
            color: rgba(255, 255, 255, 0.9);
            font-size: 15.5px;
            line-height: 1.65;
        }

        .admin-session-card {
            min-width: 220px;
            border-radius: 18px;
            padding: 16px 18px;
            background: rgba(255, 255, 255, 0.14);
            border: 1px solid rgba(255, 255, 255, 0.24);
            backdrop-filter: blur(10px);
        }

        .admin-session-label {
            color: rgba(255, 255, 255, 0.72);
            font-size: 12px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        .admin-session-name {
            color: #ffffff;
            font-family: 'Outfit', sans-serif;
            font-size: 17px;
            font-weight: 800;
            margin-top: 6px;
            overflow-wrap: anywhere;
        }

        .kpi-card {
            background: #ffffff;
            border: 1px solid var(--admin-line);
            border-radius: 18px;
            padding: 18px;
            min-height: 132px;
            box-shadow: var(--admin-shadow);
            position: relative;
            overflow: hidden;
            transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
        }

        .kpi-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: var(--kpi-accent, var(--admin-green-600));
        }

        .kpi-card:hover {
            transform: translateY(-3px);
            border-color: rgba(22, 163, 74, 0.35);
            box-shadow: 0 18px 38px rgba(21, 128, 61, 0.17);
        }

        .kpi-card.accent-green { --kpi-accent: #16a34a; }
        .kpi-card.accent-blue { --kpi-accent: #2563eb; }
        .kpi-card.accent-amber { --kpi-accent: #f59e0b; }
        .kpi-card.accent-red { --kpi-accent: #ef4444; }
        .kpi-card.accent-teal { --kpi-accent: #14b8a6; }
        .kpi-card.accent-purple { --kpi-accent: #7c3aed; }

        .kpi-topline {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
        }

        .kpi-marker {
            width: 34px;
            height: 34px;
            border-radius: 12px;
            background: #ecfdf5;
            border: 1px solid #bbf7d0;
            background: color-mix(in srgb, var(--kpi-accent, #16a34a) 16%, #ffffff);
            border: 1px solid color-mix(in srgb, var(--kpi-accent, #16a34a) 24%, #ffffff);
        }

        .kpi-label {
            color: var(--admin-muted);
            font-size: 13px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }

        .kpi-value {
            color: var(--admin-green-900);
            font-family: 'Outfit', sans-serif;
            font-size: 34px;
            font-weight: 800;
            margin-top: 12px;
            line-height: 1.1;
        }

        .kpi-note {
            color: var(--admin-muted);
            font-size: 13px;
            margin-top: 8px;
            line-height: 1.45;
        }

        .section-heading {
            display: flex;
            align-items: flex-end;
            justify-content: space-between;
            gap: 18px;
            margin: 20px 0 14px;
            padding: 0 2px;
        }

        .section-heading h2 {
            color: var(--admin-green-900) !important;
            font-family: 'Outfit', sans-serif !important;
            font-size: 1.45rem !important;
            font-weight: 800 !important;
            margin: 0 !important;
            letter-spacing: 0 !important;
        }

        .section-heading p {
            color: var(--admin-muted) !important;
            font-size: 14px !important;
            line-height: 1.55 !important;
            margin: 5px 0 0 !important;
        }

        .section-chip {
            white-space: nowrap;
            border-radius: 999px;
            padding: 7px 12px;
            background: #ffffff;
            border: 1px solid var(--admin-line);
            color: var(--admin-green-800);
            font-size: 12px;
            font-weight: 800;
            box-shadow: 0 6px 16px rgba(21, 128, 61, 0.08);
        }

        .table-title {
            color: var(--admin-green-900);
            font-family: 'Outfit', sans-serif;
            font-size: 1.15rem;
            font-weight: 800;
            margin: 18px 0 10px;
        }

        [data-testid="stPlotlyChart"] {
            background: #ffffff;
            border: 1px solid var(--admin-line);
            border-radius: 18px;
            padding: 10px 12px;
            box-shadow: var(--admin-shadow);
            margin-bottom: 14px;
        }

        [data-testid="stDataFrame"] {
            border: 1px solid var(--admin-line);
            border-radius: 18px;
            overflow: hidden;
            box-shadow: var(--admin-shadow);
        }

        .status-pill {
            display: inline-block;
            border-radius: 999px;
            padding: 4px 10px;
            font-size: 12px;
            font-weight: 700;
            background: #dcfce7;
            color: #166534;
        }
        .status-pill.warn {
            background: #fef3c7;
            color: #92400e;
        }
        .status-pill.danger {
            background: #fee2e2;
            color: #991b1b;
        }
        div[data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid var(--admin-line);
            border-radius: 18px;
            padding: 14px;
            box-shadow: var(--admin-shadow);
        }

        .stTextInput input {
            border-radius: 12px !important;
            border: 1px solid rgba(22, 163, 74, 0.25) !important;
            background: #ffffff !important;
        }

        .stTextInput input:focus {
            border-color: var(--admin-green-500) !important;
            box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.16) !important;
        }

        @media (max-width: 900px) {
            [data-testid="block-container"] {
                padding: 1rem 1rem 3rem !important;
            }

            .admin-header {
                padding: 26px 22px;
                border-radius: 18px;
            }

            .admin-header-content,
            .section-heading {
                display: block;
            }

            .admin-session-card {
                margin-top: 18px;
                min-width: 0;
            }

            .admin-header h1 {
                font-size: 2rem !important;
            }

            .section-chip {
                display: inline-block;
                margin-top: 10px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _escape(value: Any) -> str:
    return html.escape(str(value if value is not None else ""))


def _format_value(value: Any) -> str:
    try:
        return f"{int(value):,}"
    except (TypeError, ValueError):
        return _escape(value)


def render_section_heading(title: str, subtitle: str, chip: str | None = None) -> None:
    chip_markup = f'<div class="section-chip">{_escape(chip)}</div>' if chip else ""
    st.markdown(
        f"""
        <div class="section-heading">
            <div>
                <h2>{_escape(title)}</h2>
                <p>{_escape(subtitle)}</p>
            </div>
            {chip_markup}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_header(admin: Dict[str, Any]) -> None:
    name = admin.get("full_name") or admin.get("email") or "Admin"
    safe_name = _escape(name)
    st.markdown(
        f"""
        <div class="admin-header">
            <div class="admin-header-content">
                <div>
                    <div class="admin-kicker">Admin console</div>
                    <h1>Admin Dashboard</h1>
                    <p>Monitor government scheme assistant usage, citizen profiles, recommendation trends, and fraud checks from one polished control view.</p>
                </div>
                <div class="admin-session-card">
                    <div class="admin-session-label">Signed in as</div>
                    <div class="admin-session-name">{safe_name}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_login() -> tuple[str, str, bool]:
    inject_admin_styles()
    st.markdown(
        """
        <div class="admin-header">
            <div class="admin-header-content">
                <div>
                    <div class="admin-kicker">Secure access</div>
                    <h1>Admin Login</h1>
                    <p>Access analytics and operational monitoring for the government schemes assistant.</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, center, right = st.columns([1, 1.2, 1])
    with center:
        with st.form("admin_login_form", clear_on_submit=False):
            email = st.text_input("Admin email")
            password = st.text_input("Admin password", type="password")
            submitted = st.form_submit_button("Sign in")

    return email, password, submitted


def render_sidebar() -> str:
    st.sidebar.markdown("## Admin Console")
    st.sidebar.caption("Analytics workspace")
    selected = st.sidebar.radio(
        "Navigation",
        [
            "Overview",
            "User Demographics",
            "Scheme Analytics",
            "Fraud Reports",
        ],
    )

    st.sidebar.divider()
    st.sidebar.caption("Data refreshes after admin logout and login.")

    if st.sidebar.button("Admin logout"):
        for key in ["admin_logged_in", "admin_user", "admin_payload"]:
            st.session_state.pop(key, None)
        st.session_state.login_mode = "admin"
        st.switch_page("pages/login.py")

    return selected


def render_kpi_cards(kpis: Dict[str, Any]) -> None:
    cards = [
        ("Total Users", kpis.get("total_users", 0), "Registered citizen accounts", "accent-green"),
        ("Profiles", kpis.get("profiles", 0), "Completed eligibility profiles", "accent-blue"),
        ("Conversations", kpis.get("conversations", 0), "Saved chatbot sessions", "accent-teal"),
        ("Messages", kpis.get("messages", 0), "Stored chat messages", "accent-purple"),
        ("Scheme Views", kpis.get("scheme_views", 0), "Tracked recommendation views", "accent-amber"),
        ("Fraud Reports", kpis.get("fraud_reports", 0), "Submitted fraud checks", "accent-red"),
        ("Risky Reports", kpis.get("risky_reports", 0), "Suspicious or fraud verdicts", "accent-red"),
        ("States Covered", kpis.get("states", 0), "Unique profile states", "accent-green"),
    ]

    for row_start in range(0, len(cards), 4):
        columns = st.columns(4)
        for column, (label, value, note, accent) in zip(columns, cards[row_start : row_start + 4]):
            with column:
                st.markdown(
                    f"""
                    <div class="kpi-card {accent}">
                        <div class="kpi-topline">
                            <div class="kpi-label">{_escape(label)}</div>
                            <div class="kpi-marker"></div>
                        </div>
                        <div class="kpi-value">{_format_value(value)}</div>
                        <div class="kpi-note">{_escape(note)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        st.write("")


def render_overview(payload: Dict[str, Any]) -> None:
    render_section_heading(
        "Operational Overview",
        "A quick read on platform adoption, assistant activity, and risk monitoring.",
        "Live snapshot",
    )
    render_kpi_cards(payload["kpis"])

    left, right = st.columns(2)
    with left:
        render_time_series(payload["users"], "created_at", "New Users Over Time")
    with right:
        render_time_series(payload["messages"], "created_at", "Message Volume")

    render_popular_schemes(payload["popular_schemes"])

    if payload.get("errors"):
        with st.expander("Optional Supabase tables not available"):
            st.write(
                "Some analytics tables may not exist yet. The dashboard will still show available data."
            )
            st.code("\n".join(payload["errors"][:8]))


def render_demographics(payload: Dict[str, Any]) -> None:
    render_section_heading(
        "User Demographics",
        "Understand who is using the assistant and which eligibility profiles are complete.",
        "Profiles",
    )
    profiles = pd.DataFrame(payload["profiles"])
    if profiles.empty:
        st.info("No profile records found yet.")
        return

    left, right = st.columns(2)
    with left:
        render_count_chart(profiles, "gender", "Gender Distribution", chart="pie")
    with right:
        render_age_chart(profiles)

    left, right = st.columns(2)
    with left:
        render_count_chart(profiles, "state", "Top States", limit=10)
    with right:
        render_count_chart(profiles, "category", "Social Category")

    left, right = st.columns(2)
    with left:
        render_count_chart(profiles, "education_level", "Education Level")
    with right:
        render_income_chart(profiles)

    st.markdown('<div class="table-title">Profile Records</div>', unsafe_allow_html=True)
    visible_columns = [
        column
        for column in [
            "full_name",
            "gender",
            "age",
            "category",
            "state",
            "district",
            "income",
            "education_level",
            "employment_status",
            "rural",
            "bpl_card",
            "disability",
        ]
        if column in profiles.columns
    ]
    st.dataframe(profiles[visible_columns], use_container_width=True, hide_index=True)


def render_scheme_analytics(payload: Dict[str, Any]) -> None:
    render_section_heading(
        "Scheme Analytics",
        "See which schemes citizens are discovering most often through recommendations and chat.",
        "Recommendations",
    )
    rows = payload["popular_schemes"]
    render_popular_schemes(rows, height=440)

    if rows:
        st.markdown('<div class="table-title">Ranked Schemes</div>', unsafe_allow_html=True)
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    else:
        st.info(
            "No scheme view data yet. Create the scheme_views table or generate recommendations to start tracking."
        )

    raw_views = pd.DataFrame(payload["scheme_views"])
    if not raw_views.empty:
        st.markdown('<div class="table-title">Recent Scheme Views</div>', unsafe_allow_html=True)
        columns = [column for column in ["scheme_name", "source", "user_id", "created_at"] if column in raw_views]
        st.dataframe(raw_views[columns].head(100), use_container_width=True, hide_index=True)


def render_fraud_dashboard(payload: Dict[str, Any]) -> None:
    render_section_heading(
        "Fraud Reports",
        "Track recent fraud checks and identify suspicious or risky scheme messages.",
        "Risk review",
    )
    reports = pd.DataFrame(payload["fraud_reports"])
    if reports.empty:
        st.info(
            "No fraud reports found yet. Create the fraud_reports table in Supabase, then ask a logged-in user to analyze a message on the Fraud Detection page."
        )
        return

    left, right = st.columns(2)
    with left:
        render_count_chart(reports, "verdict", "Fraud Verdicts", chart="pie")
    with right:
        render_count_chart(reports, "confidence", "Confidence Levels")

    render_time_series(reports.to_dict("records"), "created_at", "Fraud Checks Over Time")

    st.markdown('<div class="table-title">Latest Reports</div>', unsafe_allow_html=True)
    display = reports.copy()
    if "message" in display.columns:
        display["message"] = display["message"].astype(str).str.slice(0, 160)
    columns = [
        column
        for column in ["created_at", "verdict", "confidence", "message", "reasoning", "user_id"]
        if column in display.columns
    ]
    st.dataframe(display[columns].head(100), use_container_width=True, hide_index=True)


def render_count_chart(
    data: pd.DataFrame,
    column: str,
    title: str,
    chart: str = "bar",
    limit: int = 8,
) -> None:
    if data.empty or column not in data.columns:
        st.info(f"No data available for {title}.")
        return

    counts = (
        data[column]
        .fillna("Unknown")
        .astype(str)
        .replace("", "Unknown")
        .value_counts()
        .head(limit)
        .reset_index()
    )
    counts.columns = [column, "count"]

    if chart == "pie":
        fig = px.pie(counts, names=column, values="count", title=title, color_discrete_sequence=COLORWAY)
    else:
        fig = px.bar(
            counts,
            x=column,
            y="count",
            title=title,
            color=column,
            color_discrete_sequence=COLORWAY,
        )

    style_figure(fig)
    st.plotly_chart(fig, use_container_width=True)


def render_age_chart(profiles: pd.DataFrame) -> None:
    if "age" not in profiles.columns:
        st.info("No age data available.")
        return

    ages = pd.to_numeric(profiles["age"], errors="coerce")
    age_groups = pd.cut(
        ages,
        bins=[0, 18, 25, 40, 60, 200],
        labels=["Under 18", "18-25", "26-40", "41-60", "60+"],
        include_lowest=True,
    )
    counts = age_groups.value_counts().sort_index().reset_index()
    counts.columns = ["age_group", "count"]
    fig = px.bar(
        counts,
        x="age_group",
        y="count",
        title="Age Groups",
        color="age_group",
        color_discrete_sequence=COLORWAY,
    )
    style_figure(fig)
    st.plotly_chart(fig, use_container_width=True)


def render_income_chart(profiles: pd.DataFrame) -> None:
    if "income" not in profiles.columns:
        st.info("No income data available.")
        return

    incomes = pd.to_numeric(profiles["income"], errors="coerce")
    income_groups = pd.cut(
        incomes,
        bins=[-1, 50000, 100000, 250000, 500000, 1000000000],
        labels=["0-50k", "50k-1L", "1L-2.5L", "2.5L-5L", "5L+"],
    )
    counts = income_groups.value_counts().sort_index().reset_index()
    counts.columns = ["income_group", "count"]
    fig = px.bar(
        counts,
        x="income_group",
        y="count",
        title="Annual Income Bands",
        color="income_group",
        color_discrete_sequence=COLORWAY,
    )
    style_figure(fig)
    st.plotly_chart(fig, use_container_width=True)


def render_time_series(rows: List[Dict[str, Any]], date_column: str, title: str) -> None:
    data = pd.DataFrame(rows)
    if data.empty or date_column not in data.columns:
        st.info(f"No data available for {title}.")
        return

    dates = pd.to_datetime(data[date_column], errors="coerce").dropna()
    if dates.empty:
        st.info(f"No dated records available for {title}.")
        return

    counts = dates.dt.date.value_counts().sort_index().reset_index()
    counts.columns = ["date", "count"]
    fig = px.line(counts, x="date", y="count", markers=True, title=title)
    fig.update_traces(line_color="#2563eb", marker_color="#16a34a")
    style_figure(fig)
    st.plotly_chart(fig, use_container_width=True)


def render_popular_schemes(rows: List[Dict[str, Any]], height: int = 360) -> None:
    if not rows:
        st.info("No scheme analytics data available yet.")
        return

    data = pd.DataFrame(rows).sort_values("views", ascending=True)
    fig = px.bar(
        data,
        x="views",
        y="scheme_name",
        orientation="h",
        color="views",
        color_continuous_scale=["#dbeafe", "#2563eb"],
        title="Most Viewed Schemes",
        height=height,
    )
    style_figure(fig)
    fig.update_layout(yaxis_title="", xaxis_title="Views")
    st.plotly_chart(fig, use_container_width=True)


def style_figure(fig: go.Figure) -> None:
    fig.update_layout(
        template="plotly_white",
        margin=dict(l=10, r=10, t=48, b=10),
        font=dict(color="#172033", size=13, family="DM Sans"),
        title=dict(font=dict(size=17, color="#14532d", family="Outfit"), x=0.02),
        legend=dict(orientation="h", y=-0.2),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    fig.update_xaxes(
        gridcolor="#e5f4e9",
        zerolinecolor="#d9eadf",
        linecolor="#d1fae5",
        tickfont=dict(color="#4b5563"),
        title_font=dict(color="#166534"),
    )
    fig.update_yaxes(
        gridcolor="#eef7f0",
        zerolinecolor="#d9eadf",
        linecolor="#d1fae5",
        tickfont=dict(color="#4b5563"),
        title_font=dict(color="#166534"),
    )
