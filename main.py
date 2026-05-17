import streamlit as st
import html as html_lib
from components.app_initializer import initialize_app
from components.profile_service import get_profile
from components.navbar import render_navbar

initialize_app()
st.set_page_config(page_title="Empower AI Platform", layout="wide")

# Hide default multipage sidebar
st.markdown("""
<style>
[data-testid="stSidebarNav"] {display: none;}
</style>
""", unsafe_allow_html=True)


# -------------------------
# GLOBAL CSS
# -------------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800;900&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > div:first-child,
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: #e8f5e9 !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 60% 50% at 10% 0%,  rgba(34,197,94,0.18) 0%, transparent 60%),
        radial-gradient(ellipse 50% 40% at 90% 100%, rgba(22,163,74,0.12) 0%, transparent 55%),
        #e8f5e9 !important;
    min-height: 100vh;
}

[data-testid="stHeader"] { background: transparent !important; }

[data-testid="block-container"] {
    padding: 2.5rem 3rem 5rem !important;
    max-width: 1300px !important;
}

/* ── Hero Section ── */
.hero-section {
    text-align: center;
    padding: 70px 40px 55px;
}
.hero-section h1 {
    font-family: 'Outfit', sans-serif !important;
    font-size: 4rem !important;
    font-weight: 900 !important;
    line-height: 1.08 !important;
    letter-spacing: -1.5px !important;
    color: #14532d !important;
    margin-bottom: 20px !important;
}
.hero-section p {
    font-size: 1.1rem !important;
    color: #4b7a5a !important;
    max-width: 620px !important;
    margin: 0 auto !important;
    line-height: 1.7 !important;
}

/* ── Feature Cards ── */
.feature-card {
    background: #ffffff;
    border: 1px solid rgba(22,163,74,0.18);
    border-radius: 20px;
    padding: 36px 28px 28px;
    text-align: center;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    margin-bottom: 12px;
    position: relative;
    overflow: hidden;
}
.feature-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, transparent, rgba(34,197,94,0.6), transparent);
}
.feature-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 40px rgba(22,163,74,0.15);
    border-color: rgba(34,197,94,0.35);
}
.card-icon-wrap {
    width: 66px; height: 66px;
    border-radius: 16px;
    display: flex; align-items: center; justify-content: center;
    font-size: 28px;
    margin: 0 auto 18px;
}
.icon-green { background: rgba(34,197,94,0.12); }
.icon-teal  { background: rgba(20,184,166,0.12); }
.icon-red   { background: rgba(239,68,68,0.10);  }
.card-title {
    font-family: 'Outfit', sans-serif !important;
    font-size: 1.15rem !important;
    font-weight: 700 !important;
    color: #14532d !important;
    margin-bottom: 8px !important;
}
.card-desc {
    font-size: 0.88rem !important;
    color: #6b8f75 !important;
    line-height: 1.6 !important;
    margin-bottom: 22px !important;
}

/* ── All Buttons ── */
.stButton > button {
    width: 100% !important;
    border-radius: 12px !important;
    padding: 14px 20px !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px !important;
    border: none !important;
    background: linear-gradient(135deg, #16a34a, #22c55e) !important;
    color: white !important;
    box-shadow: 0 4px 14px rgba(22,163,74,0.30) !important;
    transition: all 0.2s cubic-bezier(0.34,1.56,0.64,1) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    box-shadow: 0 8px 22px rgba(22,163,74,0.45) !important;
    background: linear-gradient(135deg, #15803d, #16a34a) !important;
}
.stButton > button:active { transform: scale(0.99) !important; }

/* Fraud red button */
div[data-testid="column"]:last-child .stButton > button {
    background: linear-gradient(135deg, #dc2626, #ef4444) !important;
    box-shadow: 0 4px 14px rgba(220,38,38,0.28) !important;
}
div[data-testid="column"]:last-child .stButton > button:hover {
    background: linear-gradient(135deg, #b91c1c, #dc2626) !important;
    box-shadow: 0 8px 22px rgba(220,38,38,0.42) !important;
}

/* Dashboard nav buttons — white outlined */
.nav-btn-row .stButton > button {
    background: #ffffff !important;
    color: #15803d !important;
    border: 1.5px solid rgba(22,163,74,0.30) !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06) !important;
}
.nav-btn-row .stButton > button:hover {
    background: linear-gradient(135deg, #16a34a, #22c55e) !important;
    color: white !important;
    border-color: transparent !important;
    box-shadow: 0 8px 20px rgba(22,163,74,0.35) !important;
}

/* Logout button */
.logout-row .stButton > button {
    background: #fff1f2 !important;
    color: #dc2626 !important;
    border: 1.5px solid rgba(220,38,38,0.20) !important;
    box-shadow: none !important;
}
.logout-row .stButton > button:hover {
    background: linear-gradient(135deg, #dc2626, #ef4444) !important;
    color: white !important;
    border-color: transparent !important;
    box-shadow: 0 8px 20px rgba(220,38,38,0.28) !important;
}

/* ── Dashboard Header ── */
.dashboard-header {
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, #0f6b32 0%, #16a34a 50%, #22c55e 100%);
    padding: 52px 48px;
    border-radius: 22px;
    text-align: center;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 16px 50px rgba(22,163,74,0.28), 0 1px 0 rgba(255,255,255,0.12) inset;
}
.dashboard-header::before {
    content: '';
    position: absolute;
    top: -80px; left: -80px;
    width: 300px; height: 300px;
    background: rgba(255,255,255,0.06);
    border-radius: 50%;
}
.dashboard-header::after {
    content: '';
    position: absolute;
    bottom: -100px; right: -60px;
    width: 360px; height: 360px;
    background: rgba(255,255,255,0.04);
    border-radius: 50%;
}
.dashboard-header h1 {
    font-family: 'Outfit', sans-serif !important;
    font-size: 2.5rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.5px !important;
    margin-bottom: 8px !important;
}
.dashboard-header p {
    font-size: 1.05rem !important;
    font-weight: 300 !important;
    opacity: 0.9 !important;
}

/* ── Profile Card wrapper (targets the st.container) ── */
div[data-testid="stVerticalBlock"] > div.profile-container-target {
    background: #ffffff;
}

/* Style the Streamlit container used as profile card */
.profile-card-container {
    background: #ffffff !important;
    border: 1px solid rgba(22,163,74,0.20) !important;
    border-radius: 20px !important;
    padding: 0 !important;
    box-shadow: 0 6px 24px rgba(22,163,74,0.10) !important;
    overflow: hidden !important;
    position: relative !important;
}

/* Top accent bar for the profile block */
.profile-top-bar {
    height: 4px;
    background: linear-gradient(90deg, #16a34a, #22c55e, #86efac);
    border-radius: 20px 20px 0 0;
    margin-bottom: 0;
}

.profile-inner {
    padding: 28px 36px 32px;
}

.profile-section-title {
    font-family: 'Outfit', sans-serif;
    font-size: 1.25rem;
    font-weight: 700;
    color: #14532d;
    margin-bottom: 18px;
    padding-bottom: 12px;
    border-bottom: 2px solid #dcfce7;
}

.eligibility-title {
    font-family: 'Outfit', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #14532d;
    margin: 20px 0 14px;
    padding-bottom: 10px;
    border-bottom: 2px solid #dcfce7;
}

.profile-divider {
    border: none;
    border-top: 1px solid #d1fae5;
    margin: 20px 0;
}

/* ── st.write() rows inside the profile container ── */
.profile-card-container [data-testid="stMarkdownContainer"] p {
    font-size: 15px !important;
    color: #374151 !important;
    padding: 6px 0 !important;
    border-bottom: 1px solid #f0fdf4 !important;
}
.profile-card-container [data-testid="stMarkdownContainer"] strong {
    color: #166534 !important;
    font-weight: 600 !important;
}

/* Badge pills */
.badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
}
.badge-yes { background: #dcfce7; color: #15803d; }
.badge-no  { background: #fee2e2; color: #dc2626; }

/* ── General text ── */
[data-testid="stMarkdownContainer"] p {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    color: #374151 !important;
    line-height: 1.65 !important;
}
[data-testid="stMarkdownContainer"] strong {
    color: #166534 !important;
    font-weight: 600 !important;
}
h2, h3 {
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    color: #14532d !important;
}
hr {
    border: none !important;
    border-top: 1px solid #d1fae5 !important;
    margin: 20px 0 !important;
}
[data-testid="stHorizontalBlock"] {
    gap: 18px !important;
    align-items: stretch !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #e8f5e9; }
::-webkit-scrollbar-thumb { background: #86efac; border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: #16a34a; }

/* ── Animations ── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}
.hero-section     { animation: fadeUp 0.45s ease both; }
.feature-card     { animation: fadeUp 0.50s ease both; }
.dashboard-header { animation: fadeUp 0.45s ease both; }

</style>
""", unsafe_allow_html=True)


# ── Helper ──────────────────────────────────────────
def e(val):
    """HTML-escape a profile value safely."""
    return html_lib.escape(str(val)) if val is not None else ""

def badge(val):
    cls = "badge-yes" if val == "Yes" else "badge-no"
    return f'<span class="badge {cls}">{val}</span>'


# -------------------------
# SESSION DEFAULTS
# -------------------------
if "page" not in st.session_state:
    st.session_state.page = "landing"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# -------------------------
# LANDING PAGE
# -------------------------
def landing_page():

    st.markdown("""
    <div class="hero-section">
        <h1>Government Schemes<br>Assistant</h1>
        <p>Empowering citizens with verified information about government schemes, fraud detection, and personalized recommendations.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3, gap="large")

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon-wrap icon-green">🔐</div>
            <div class="card-title">Secure Login</div>
            <div class="card-desc">Access your personalized dashboard</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🔐  Login"):
            st.session_state.page = "login"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon-wrap icon-teal">📝</div>
            <div class="card-title">Create Account</div>
            <div class="card-desc">Join and explore eligible schemes</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("📝  Signup"):
            st.session_state.page = "signup"
            st.rerun()

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon-wrap icon-red">🚨</div>
            <div class="card-title">Fraud Detection</div>
            <div class="card-desc">Detect and report fraudulent schemes</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🚨  Fraud Detection"):
            st.session_state.page = "fraud"
            st.rerun()


# -------------------------
# DASHBOARD
# -------------------------
def dashboard():

    # Ensure profile exists
    if "profile" not in st.session_state or st.session_state.profile is None:
        if "user_id" in st.session_state:
            profile = get_profile(st.session_state.user_id)
            if profile:
                st.session_state.profile = profile
            else:
                st.error("Session expired. Please login again.")
                st.session_state.clear()
                st.rerun()
        else:
            st.error("Session expired. Please login again.")
            st.session_state.clear()
            st.rerun()

    profile = st.session_state.profile

    # Dashboard header
    st.markdown(f"""
    <div class="dashboard-header">
        <h1>🏠 User Dashboard</h1>
        <p>Welcome back, {e(profile['full_name'])}</p>
    </div>
    """, unsafe_allow_html=True)

    # Nav buttons
    st.markdown('<div class="nav-btn-row">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3, gap="large")
    with col1:
        if st.button("💬 Chatbot"):
            st.session_state.page = "chatbot"
            st.rerun()
    with col2:
        if st.button("🎯 Scheme Recommendation"):
            st.session_state.page = "recommendation"
            st.rerun()
    with col3:
        if st.button("🚨 Fraud Detection"):
            st.session_state.page = "fraud"
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Profile card: top bar + inner content via st.container ──
    rural      = "Yes" if profile.get("rural")          else "No"
    minority   = "Yes" if profile.get("minority")       else "No"
    disability = "Yes" if profile.get("disability")     else "No"
    bpl        = "Yes" if profile.get("bpl_card")       else "No"
    aadhaar    = "Yes" if profile.get("aadhaar_linked") else "No"

    # Top accent bar
    st.markdown('<div style="height:4px;background:linear-gradient(90deg,#16a34a,#22c55e,#86efac);border-radius:20px 20px 0 0;margin-bottom:-2px;"></div>', unsafe_allow_html=True)

    with st.container(border=True):
        # Section: Your Profile
        st.markdown('<div class="profile-section-title">👤 Your Profile</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.write("**Full Name:**", e(profile["full_name"]))
            st.write("**Gender:**", e(profile["gender"]))
            st.write("**Age:**", e(profile["age"]))
            st.write("**Marital Status:**", e(profile["marital_status"]))
            st.write("**Category:**", e(profile["category"]))
            st.write("**Education Level:**", e(profile["education_level"]))
        with col2:
            st.write("**State:**", e(profile["state"]))
            st.write("**District:**", e(profile["district"]))
            st.write("**Rural Area:**", rural)
            st.write("**Annual Income:** ₹", e(profile["income"]))
            st.write("**Employment Status:**", e(profile["employment_status"]))
            st.write("**Occupation:**", e(profile["occupation"]))

        st.markdown('<hr class="profile-divider">', unsafe_allow_html=True)

        # Section: Eligibility
        st.markdown('<div class="eligibility-title">📌 Eligibility Indicators</div>', unsafe_allow_html=True)

        col3, col4 = st.columns(2)
        with col3:
            st.write("**Minority:**", minority)
            st.write("**Disability:**", disability)
        with col4:
            st.write("**BPL Card:**", bpl)
            st.write("**Aadhaar Linked:**", aadhaar)

    st.markdown("<br>", unsafe_allow_html=True)

    # Logout
    st.markdown('<div class="logout-row">', unsafe_allow_html=True)
    if st.button("🚪 Logout"):
        st.session_state.clear()
        st.session_state.page = "landing"
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)


# -------------------------
# ROUTER
# -------------------------
if not st.session_state.logged_in:

    if st.session_state.page == "landing":
        landing_page()

    elif st.session_state.page == "login":
        st.switch_page("pages/login.py")

    elif st.session_state.page == "signup":
        st.switch_page("pages/signup.py")

    elif st.session_state.page == "fraud":
        st.switch_page("pages/fraud_detection.py")

else:

    if st.session_state.page == "landing":
        dashboard()

    elif st.session_state.page == "chatbot":
        st.switch_page("pages/chatbot.py")

    elif st.session_state.page == "recommendation":
        st.switch_page("pages/recommendation.py")

    elif st.session_state.page == "fraud":
        st.switch_page("pages/fraud_detection.py")