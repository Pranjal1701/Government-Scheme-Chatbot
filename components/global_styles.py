import streamlit as st

def load_global_styles():

    st.markdown("""
    <style>

    .stApp{
    background: linear-gradient(135deg,#f6f9f7,#edf5ef);
    font-family: 'Inter', sans-serif;
    }

    /* Navbar buttons only */

    .navbar-btn button{
        background:linear-gradient(135deg,#2e7d32,#66bb6a);
        color:white;
        border:none;
        border-radius:30px;
        padding:10px 22px;
        font-weight:600;
        transition:0.25s;
    }

    .navbar-btn button:hover{
        transform:translateY(-2px);
        box-shadow:0 6px 15px rgba(0,0,0,0.15);
    }

    /* Divider */

    .navbar-divider{
        margin-top:15px;
        margin-bottom:20px;
    }

    </style>
    """, unsafe_allow_html=True)