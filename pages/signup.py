import streamlit as st
from components.auth_service import signup_user

# 1. Page Config
st.set_page_config(page_title="Create Account - Government Schemes Assistant", layout="wide")

# 2. Refined CSS: Removing Oval Shapes & Adding Rural Empowerment Aesthetic
st.markdown("""
    <style>
    /* Gradient Background */
    .stApp {
        background: linear-gradient(135deg, #f0fdf4 0%, #e2e8f0 100%);
    }

    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Modern Card Design: Fixed radius for professional look */
    div[data-testid="stForm"] {
        background: white !important;
        padding: 40px !important;
        border-radius: 12px !important;
        border: 1px solid #e2e8f0 !important;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05) !important;
    }

    /* Section Headers: Clean Left-Accent Style */
    .section-header {
        color: #1e293b;
        font-size: 1.1rem;
        font-weight: 700;
        margin-top: 20px;
        margin-bottom: 15px;
        border-left: 5px solid #22c55e;
        padding-left: 15px;
        line-height: 1.2;
    }

    /* Input Field Refinement: Removed the 'Oval' look */
    .stTextInput input, 
    .stSelectbox div[data-baseweb="select"], 
    .stNumberInput input {
        border-radius: 6px !important; /* Rectangular with very slight rounding */
        border: 1px solid #cbd5e1 !important;
        background-color: #ffffff !important;
        padding: 8px 12px !important;
    }

    /* Focus State: Soft Green Glow */
    .stTextInput input:focus {
        border-color: #22c55e !important;
        box-shadow: 0 0 0 2px rgba(34, 197, 94, 0.2) !important;
    }

    /* Checkbox Styling */
    .stCheckbox {
        margin-top: 8px;
    }

    /* Action Button: Rectangular & Bold */
    div.stButton > button {
        width: 100%;
        background-color: #16a34a !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
        padding: 14px 20px !important;
        font-size: 18px !important;
        font-weight: 700 !important;
        transition: all 0.2s ease !important;
        margin-top: 20px;
    }

    div.stButton > button:hover {
        background-color: #15803d !important;
        box-shadow: 0 4px 12px rgba(22, 163, 74, 0.2);
    }
    
    /* Top Banner */
    .signup-banner {
        background: linear-gradient(135deg, #16a34a 0%, #22c55e 100%);
        padding: 35px;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 25px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. UI Layout
_, center_col, _ = st.columns([1, 4, 1])

with center_col:
    st.markdown("""
        <div class="signup-banner">
            <h2 style='color: white; margin:0; font-weight: 800;'>📝 Create Your Profile</h2>
            <p style='margin:0; opacity: 0.9; font-size: 1.1rem;'>Join the Government Schemes Assistant Portal</p>
        </div>
    """, unsafe_allow_html=True)

    with st.form("signup_form", clear_on_submit=False):
        
        # --- Section 1: Account Credentials ---
        st.markdown('<p class="section-header">Account Credentials</p>', unsafe_allow_html=True)
        acc_col1, acc_col2 = st.columns(2)
        with acc_col1:
            username = st.text_input("Username", placeholder="Choose a unique username")
            email = st.text_input("Email", placeholder="example@mail.com")
        with acc_col2:
            password = st.text_input("Password", type="password", placeholder="Enter a strong password")
            st.write("") 

        # --- Section 2: Personal Information ---
        st.markdown('<p class="section-header">Personal Details</p>', unsafe_allow_html=True)
        pers_col1, pers_col2, pers_col3 = st.columns(3)
        with pers_col1:
            full_name = st.text_input("Full Name")
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        with pers_col2:
            age = st.number_input("Age", min_value=1, max_value=120, value=25)
            marital_status = st.selectbox("Marital Status", ["Single", "Married"])
        with pers_col3:
            category = st.selectbox("Category", ["General", "OBC", "SC", "ST"])
            st.markdown("<div style='padding-top:10px'></div>", unsafe_allow_html=True)
            minority = st.checkbox("Minority Community")
            disability = st.checkbox("Person with Disability")

        # --- Section 3: Location & Socio-Economic Status ---
        st.markdown('<p class="section-header">Location & Status</p>', unsafe_allow_html=True)
        loc_col1, loc_col2 = st.columns(2)
        with loc_col1:
            state = st.text_input("State")
            district = st.text_input("District")
            rural = st.checkbox("I live in a Rural Area")
        with loc_col2:
            income = st.number_input("Annual Income (₹)", min_value=0, step=1000)
            employment_status = st.selectbox("Employment Status", ["Employed", "Unemployed", "Student"])
            
        # --- Section 4: Education & Misc ---
        st.markdown('<p class="section-header">Education & Documents</p>', unsafe_allow_html=True)
        misc_col1, misc_col2 = st.columns(2)
        with misc_col1:
            occupation = st.text_input("Occupation")
            education_level = st.selectbox("Education Level", ["Primary", "Secondary", "Graduate", "Postgraduate"])
        with misc_col2:
            st.markdown("<div style='padding-top:25px'></div>", unsafe_allow_html=True)
            bpl_card = st.checkbox("BPL Card Holder")
            aadhaar_linked = st.checkbox("Aadhaar Linked to Mobile")

        # Submit Button
        submitted = st.form_submit_button("Complete Registration")

    # Footer
    st.markdown("<p style='text-align: center; color: #64748b; margin-top:20px;'>Already have an account? <a href='login' target='_self' style='color: #16a34a; font-weight:bold;'>Login here</a></p>", unsafe_allow_html=True)

# 4. Logic
if submitted:
    user_data = {"username": username, "email": email, "password": password}
    profile_data = {
        "full_name": full_name, "gender": gender, "age": age,
        "marital_status": marital_status, "category": category,
        "minority": minority, "disability": disability,
        "state": state, "district": district, "rural": rural,
        "income": income, "employment_status": employment_status,
        "occupation": occupation, "education_level": education_level,
        "bpl_card": bpl_card, "aadhaar_linked": aadhaar_linked
    }

    result = signup_user(user_data, profile_data)

    if result["success"]:
        st.success(f"✅ {result['message']}")
        st.balloons()
        st.switch_page("login.py") 
    else:
        st.error(result["message"])