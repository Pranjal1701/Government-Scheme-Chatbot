import streamlit as st

from components.admin_dashboard_service import AdminDashboardService
from components.admin_dashboard_ui import (
    inject_admin_styles,
    render_demographics,
    render_fraud_dashboard,
    render_header,
    render_overview,
    render_scheme_analytics,
    render_sidebar,
)


st.set_page_config(page_title="Admin Dashboard", layout="wide")


def require_admin_login() -> None:
    if st.session_state.get("admin_logged_in"):
        if "admin_payload" not in st.session_state:
            st.session_state.admin_payload = AdminDashboardService().get_dashboard_payload()
        return

    st.warning("Please login as admin first.")
    st.switch_page("pages/login.py")


def main() -> None:
    require_admin_login()
    inject_admin_styles()
    render_header(st.session_state.get("admin_user", {}))

    selected_page = render_sidebar()
    payload = st.session_state.get("admin_payload") or AdminDashboardService().get_dashboard_payload()

    if selected_page == "Overview":
        render_overview(payload)
    elif selected_page == "User Demographics":
        render_demographics(payload)
    elif selected_page == "Scheme Analytics":
        render_scheme_analytics(payload)
    elif selected_page == "Fraud Reports":
        render_fraud_dashboard(payload)


if __name__ == "__main__":
    main()
