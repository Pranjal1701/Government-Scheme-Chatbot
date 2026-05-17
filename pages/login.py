import streamlit as st
from components.admin_auth_service import login_admin
from components.admin_dashboard_service import AdminDashboardService
from components.auth_service import login_user
from components.profile_service import get_profile

# 1. Page Config
st.set_page_config(page_title="Login - Government Schemes Assistant", layout="wide")

# 2. Advanced Custom CSS
st.markdown("""
    <style>
    /* Gradient Background covering the whole screen */
    .stApp {
        background: linear-gradient(135deg, #f0fdf4 0%, #fffbeb 100%);
    }

    /* Hide default Streamlit elements for a cleaner look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Center the login container */
    .main-container {
        display: flex;
        justify-content: center;
        align-items: center;
        padding-top: 50px;
    }

    /* Modern Card Design */
    .login-card {
        background: white;
        padding: 2.5rem;
        border-radius: 24px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        max-width: 450px;
        width: 100%;
        border: 1px solid #e2e8f0;
    }

    /* High-Quality Green Header */
    .header-box {
        background: linear-gradient(135deg, #22c55e 0%, #16a34a 100%);
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 4px 15px rgba(34, 197, 94, 0.2);
    }

    .header-box h2 {
        color: white !important;
        font-weight: 700 !important;
        margin: 0 !important;
        font-size: 28px !important;
    }

    .header-box p {
        margin-top: 5px !important;
        opacity: 0.9;
        font-size: 14px;
    }

    /* Input Field Refinement */
    .stTextInput input {
        border-radius: 12px !important;
        border: 1px solid #cbd5e1 !important;
        background-color: #f8fafc !important;
        padding: 12px !important;
    }

    .stTextInput input:focus {
        border-color: #22c55e !important;
        box-shadow: 0 0 0 1px #22c55e !important;
    }

    /* Button Refinement */
    div.stButton > button {
        width: 100%;
        background-color: #22c55e !important;
        color: white !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 14px 20px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        margin-top: 10px;
    }

    div.stButton > button:hover {
        background-color: #16a34a !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(22, 163, 74, 0.2);
    }

    /* Link Styling */
    .footer-text {
        text-align: center;
        margin-top: 20px;
        color: #64748b;
        font-size: 14px;
    }

    .footer-text a {
        color: #22c55e;
        text-decoration: none;
        font-weight: 600;
    }

    .login-mode-title {
        text-align: center;
        color: #14532d;
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 8px;
    }
    </style>
    """, unsafe_allow_html=True)

if "login_mode" not in st.session_state:
    st.session_state.login_mode = "user"

# 3. Layout Rendering
# We use empty columns to force the center column to be a specific width
_, center_col, _ = st.columns([1, 1.5, 1])

with center_col:
    # Header Section
    st.markdown("""
        <div class="header-box">
            <h2>🔐 Welcome Back</h2>
            <p>Government Schemes Assistant Portal</p>
        </div>
    """, unsafe_allow_html=True)

    mode_col1, mode_col2 = st.columns(2)
    with mode_col1:
        if st.button("User Login", type="primary" if st.session_state.login_mode == "user" else "secondary"):
            st.session_state.login_mode = "user"
            st.rerun()
    with mode_col2:
        if st.button("Admin Login", type="primary" if st.session_state.login_mode == "admin" else "secondary"):
            st.session_state.login_mode = "admin"
            st.rerun()

    # Form Section
    with st.container():
        if st.session_state.login_mode == "admin":
            st.markdown('<div class="login-mode-title">Admin Login</div>', unsafe_allow_html=True)
            # st.caption("Admin credentials are verified from the Supabase admins table.")
            email = st.text_input("Admin Email Address", placeholder="Enter admin email")
            password = st.text_input("Admin Password", type="password", placeholder="Enter admin password")
            button_label = "Sign In as Admin"
        else:
            st.markdown('<div class="login-mode-title">User Login</div>', unsafe_allow_html=True)
            email = st.text_input("Email Address", placeholder="Enter your email")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            button_label = "Sign In to Portal"
        
        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
        
        if st.button(button_label):
            if not email or not password:
                st.warning("Fields cannot be empty.")
                st.stop()

            if st.session_state.login_mode == "admin":
                result = login_admin(email, password)

                if result["success"]:
                    st.session_state.admin_logged_in = True
                    st.session_state.admin_user = result["admin"]
                    st.session_state.admin_payload = AdminDashboardService().get_dashboard_payload()
                    st.switch_page("pages/admin_dashboard.py")
                else:
                    st.error(result["message"])
                st.stop()

            result = login_user(email, password)

            if result["success"]:
                user = result["user"]
                profile = get_profile(user["id"])

                if not profile:
                    st.error("Profile not found. Please contact admin.")
                    st.stop()

                st.session_state.logged_in = True
                st.session_state.user_id = user["id"]
                st.session_state.username = user.get("username")
                st.session_state.profile = profile
                st.session_state.page = "landing"
                st.switch_page("main.py")
            else:
                st.error(result["message"])

    # Sign-up Link
    if st.session_state.login_mode == "user":
        st.markdown("""
            <div class="footer-text">
                Don't have an account? <a href="/signup" target="_self">Create an account</a>
            </div>
        """, unsafe_allow_html=True)
