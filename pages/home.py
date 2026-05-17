import streamlit as st
from components.navbar import render_navbar
# ------------------ LOGIN CHECK ------------------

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
.indicator-card{
background:white;
padding:18px;
border-radius:14px;
text-align:center;
box-shadow:0px 6px 18px rgba(0,0,0,0.08);
transition:all 0.25s ease;
}

.indicator-card:hover{
transform:translateY(-4px);
box-shadow:0px 10px 25px rgba(0,0,0,0.15);
}

.indicator-icon{
font-size:28px;
margin-bottom:6px;
}

.indicator-title{
font-size:14px;
color:#2e7d32;
font-weight:600;
}

.indicator-value{
font-size:18px;
font-weight:500;
color:#333;
}

/* Banner */

.welcome-banner{
background: linear-gradient(120deg,#1b5e20,#4caf50,#81c784);
padding:30px;
border-radius:20px;
color:white;
font-size:28px;
font-weight:600;
margin-bottom:30px;
box-shadow:0px 10px 30px rgba(0,0,0,0.1);
}

/* Section titles */

.section-title{
font-size:22px;
font-weight:600;
margin-top:20px;
margin-bottom:15px;
color:#1b5e20;
}

/* Glass cards */

.card{
background:rgba(255,255,255,0.7);
backdrop-filter: blur(10px);
border-radius:16px;
padding:22px;
box-shadow:0px 8px 25px rgba(0,0,0,0.08);
transition: all 0.3s ease;
}

.card:hover{
transform: translateY(-4px);
box-shadow:0px 12px 35px rgba(0,0,0,0.12);
}

/* Profile items */

.profile-item{
font-size:16px;
margin-bottom:8px;
color:#333;
}

.label{
font-weight:600;
color:#2e7d32;
}

/* Statistics cards */

.stat-card{
background: linear-gradient(135deg,#2e7d32,#66bb6a);
padding:20px;
border-radius:16px;
color:white;
text-align:center;
box-shadow:0px 10px 25px rgba(0,0,0,0.12);
transition:all 0.3s ease;
}

.stat-card:hover{
transform:translateY(-5px) scale(1.03);
box-shadow:0px 15px 35px rgba(0,0,0,0.2);
}

.stat-title{
font-size:14px;
opacity:0.85;
}

.stat-value{
font-size:28px;
font-weight:600;
margin-top:5px;
}

/* Logout button */

.stButton>button{
background:linear-gradient(90deg,#2e7d32,#43a047);
color:white;
border:none;
border-radius:10px;
padding:10px 22px;
font-weight:500;
}

.stButton>button:hover{
background:linear-gradient(90deg,#1b5e20,#2e7d32);
}

</style>
""", unsafe_allow_html=True)


# ------------------ WELCOME BANNER ------------------

st.markdown(f"""
<div class="welcome-banner">
🏡 Welcome back, {st.session_state.username}
<br>
<span style="font-size:16px;font-weight:400;">
Your Personalized Government Scheme Dashboard
</span>
</div>
""", unsafe_allow_html=True)


profile = st.session_state.profile


# ------------------ STATISTICS PANEL ------------------

st.markdown('<div class="section-title">📊 Profile Summary</div>', unsafe_allow_html=True)

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="stat-card">
    <div class="stat-title">Age</div>
    <div class="stat-value">{profile["age"]}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat-card">
    <div class="stat-title">Income</div>
    <div class="stat-value">₹ {profile["income"]}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stat-card">
    <div class="stat-title">Education</div>
    <div class="stat-value">{profile["education_level"]}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="stat-card">
    <div class="stat-title">Rural</div>
    <div class="stat-value">{"Yes" if profile["rural"] else "No"}</div>
    </div>
    """, unsafe_allow_html=True)


# ------------------ PERSONAL INFORMATION ------------------

st.markdown('<div class="section-title">👤 Personal Information</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="card">
    <div class="profile-item"><span class="label">Full Name:</span> {profile["full_name"]}</div>
    <div class="profile-item"><span class="label">Gender:</span> {profile["gender"]}</div>
    <div class="profile-item"><span class="label">Age:</span> {profile["age"]}</div>
    <div class="profile-item"><span class="label">Marital Status:</span> {profile["marital_status"]}</div>
    <div class="profile-item"><span class="label">Category:</span> {profile["category"]}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
    <div class="profile-item"><span class="label">State:</span> {profile["state"]}</div>
    <div class="profile-item"><span class="label">District:</span> {profile["district"]}</div>
    <div class="profile-item"><span class="label">Rural:</span> {"Yes" if profile["rural"] else "No"}</div>
    <div class="profile-item"><span class="label">Income:</span> ₹ {profile["income"]}</div>
    <div class="profile-item"><span class="label">Education:</span> {profile["education_level"]}</div>
    </div>
    """, unsafe_allow_html=True)


# ------------------ ELIGIBILITY INDICATORS ------------------

st.markdown('<div class="section-title">📌 Eligibility Indicators</div>', unsafe_allow_html=True)

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="indicator-card">
        <div class="indicator-icon">🧑‍🤝‍🧑</div>
        <div class="indicator-title">Minority</div>
        <div class="indicator-value">{"Yes" if profile["minority"] else "No"}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="indicator-card">
        <div class="indicator-icon">♿</div>
        <div class="indicator-title">Disability</div>
        <div class="indicator-value">{"Yes" if profile["disability"] else "No"}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="indicator-card">
        <div class="indicator-icon">📄</div>
        <div class="indicator-title">BPL Card</div>
        <div class="indicator-value">{"Yes" if profile["bpl_card"] else "No"}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="indicator-card">
        <div class="indicator-icon">🪪</div>
        <div class="indicator-title">Aadhaar Linked</div>
        <div class="indicator-value">{"Yes" if profile["aadhaar_linked"] else "No"}</div>
    </div>
    """, unsafe_allow_html=True)


# ------------------ LOGOUT ------------------

if st.button("Logout"):
    st.session_state.clear()
    st.switch_page("pages/login.py")