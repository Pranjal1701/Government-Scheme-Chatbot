import streamlit as st
from components.ai_recommendation_service import generate_ai_recommendations
from components.analytics_tracking_service import record_scheme_view
from components.app_initializer import initialize_app
from components.navbar import render_navbar

initialize_app()

st.set_page_config(page_title="Scheme Recommendation", layout="wide")

# 🔐 Protect page
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.switch_page("pages/login.py")

render_navbar()

# ------------------ MODERN CSS ------------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#f6f9f7,#edf5ef);
font-family: 'Inter', sans-serif;
}

/* Banner */

.banner{
background: linear-gradient(120deg,#1565c0,#42a5f5,#64b5f6);
padding:30px;
border-radius:18px;
color:white;
font-size:26px;
font-weight:600;
margin-bottom:25px;
box-shadow:0px 10px 30px rgba(0,0,0,0.1);
}

/* Button */

.stButton>button{
background:linear-gradient(90deg,#1976d2,#42a5f5);
color:white;
border:none;
border-radius:10px;
padding:10px 22px;
font-weight:500;
}

.stButton>button:hover{
background:linear-gradient(90deg,#1565c0,#1e88e5);
}

/* Scheme cards */

.scheme-card{
background:white;
padding:22px;
border-radius:16px;
box-shadow:0px 8px 25px rgba(0,0,0,0.08);
margin-bottom:20px;
transition:all 0.25s ease;
}

.scheme-card:hover{
transform:translateY(-4px);
box-shadow:0px 12px 35px rgba(0,0,0,0.15);
}

.scheme-title{
font-size:20px;
font-weight:600;
color:#1565c0;
margin-bottom:10px;
}

.section-label{
font-weight:600;
color:#2e7d32;
margin-top:10px;
}

</style>
""", unsafe_allow_html=True)

# ------------------ HEADER ------------------

st.markdown("""
<div class="banner">
🎯 AI-Powered Scheme Recommendation
<br>
<span style="font-size:15px;font-weight:400">
Personalized government schemes based on your profile
</span>
</div>
""", unsafe_allow_html=True)


profile = st.session_state.profile


# ------------------ GENERATE BUTTON ------------------

generate = st.button("Generate Recommendations")


# ------------------ RECOMMENDATION LOGIC ------------------

if generate:

    with st.spinner("Analyzing your profile..."):
        recommendations = generate_ai_recommendations(
            profile,
            st.session_state.chatbot
        )

    st.markdown("### 📋 Recommended Schemes")

    if recommendations:

        for scheme in recommendations:
            record_scheme_view(
                scheme.get("scheme_name"),
                user_id=st.session_state.get("user_id"),
                source="recommendation",
            )

            score = scheme.get("score", "N/A")
            
            st.markdown(f"""
            <div class="scheme-card">

            <div class="scheme-title">
            🏛 {scheme["scheme_name"]}
            </div>

            <div style="margin-bottom:8px;color:#ff9800;font-weight:600;">
            Eligibility Match: {score}%
            </div>

            <div class="section-label">Why Eligible?</div>
            <div>{scheme["why_eligible"]}</div>

            <div class="section-label">Benefits</div>
            <div>{scheme["benefits"]}</div>

            </div>
            """, unsafe_allow_html=True)

    else:
        st.error("Could not generate structured recommendations. Try again.")
