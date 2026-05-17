import streamlit as st
from components.fraud_detection_service import detect_fraud_scheme
from components.analytics_tracking_service import record_fraud_report
from components.app_initializer import initialize_app
from components.navbar import render_navbar
# Initialize shared services
initialize_app()

st.set_page_config(page_title="Fraud Scheme Detection", layout="wide")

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
background: linear-gradient(120deg,#b71c1c,#e53935,#ef5350);
padding:30px;
border-radius:18px;
color:white;
font-size:26px;
font-weight:600;
margin-bottom:25px;
box-shadow:0px 10px 30px rgba(0,0,0,0.1);
}

/* Input area */

textarea {
border-radius:12px !important;
border:1px solid #ddd !important;
padding:10px !important;
}

/* Buttons */

.stButton>button{
background:linear-gradient(90deg,#c62828,#e53935);
color:white;
border:none;
border-radius:10px;
padding:10px 20px;
font-weight:500;
}

.stButton>button:hover{
background:linear-gradient(90deg,#b71c1c,#c62828);
}

/* Result cards */

.result-safe{
background:#e8f5e9;
border-left:6px solid #2e7d32;
padding:20px;
border-radius:10px;
font-size:18px;
font-weight:600;
}

.result-warning{
background:#fff8e1;
border-left:6px solid #f9a825;
padding:20px;
border-radius:10px;
font-size:18px;
font-weight:600;
}

.result-danger{
background:#ffebee;
border-left:6px solid #c62828;
padding:20px;
border-radius:10px;
font-size:18px;
font-weight:600;
}

</style>
""", unsafe_allow_html=True)



# ------------------ HEADER ------------------

st.markdown("""
<div class="banner">
🚨 Fraud Scheme Detection
<br>
<span style="font-size:15px;font-weight:400">
Check whether a government scheme message is genuine or fraudulent
</span>
</div>
""", unsafe_allow_html=True)


st.write("Paste a suspicious government scheme message below to verify its authenticity.")


# ------------------ INPUT ------------------

scheme_text = st.text_area(
    "Paste suspicious scheme message here",
    height=200
)

analyze = st.button("Analyze Scheme")


# ------------------ ANALYSIS ------------------

if analyze:

    if not scheme_text.strip():
        st.warning("Please paste a scheme message to analyze.")
        st.stop()

    with st.spinner("Analyzing for fraud patterns..."):
        result = detect_fraud_scheme(
            scheme_text,
            st.session_state.chatbot
        )
        saved_to_supabase = record_fraud_report(
            scheme_text,
            result,
            user_id=st.session_state.get("user_id"),
        )

    st.markdown("---")
    st.subheader("🔍 AI Analysis Result")

    if not saved_to_supabase:
        st.warning(
            "Analysis completed, but it was not saved to Supabase. "
            "Run scripts/admin_supabase_schema.sql in Supabase SQL Editor to create fraud_reports."
        )

    if result:

        verdict = result.get("verdict", "UNKNOWN")
        confidence = result.get("confidence", "Unknown")
        reasoning = result.get("reasoning", "No reasoning provided.")

        if verdict.upper() == "SAFE":
            st.markdown(
                f'<div class="result-safe">✅ SAFE<br>Confidence Level: {confidence}</div>',
                unsafe_allow_html=True
            )

        elif verdict.upper() == "SUSPICIOUS":
            st.markdown(
                f'<div class="result-warning">⚠️ SUSPICIOUS<br>Confidence Level: {confidence}</div>',
                unsafe_allow_html=True
            )

        elif verdict.upper() == "FRAUD":
            st.markdown(
                f'<div class="result-danger">🚨 FRAUD<br>Confidence Level: {confidence}</div>',
                unsafe_allow_html=True
            )

        else:
            st.info("Unable to determine verdict clearly.")

        with st.expander("View Detailed Reasoning"):
            st.write(reasoning)

    else:
        st.error("Could not analyze the scheme properly. Try again.")
