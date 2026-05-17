import streamlit as st

def render_navbar():

    st.markdown("""
    <style>
    .nav-container{
        display:flex;
        justify-content:center;
        gap:20px;
        margin-top:10px;
        margin-bottom:20px;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        with st.container():
            st.markdown('<div class="navbar-btn">', unsafe_allow_html=True)
            if st.button("🏠 Dashboard"):
                st.session_state.page = "landing"
                st.switch_page("main.py")
            st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="navbar-btn">', unsafe_allow_html=True)
        if st.button("🤖 Chatbot"):
            st.switch_page("pages/chatbot.py")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="navbar-btn">', unsafe_allow_html=True)
        if st.button("🎯 Recommendation"):
            st.switch_page("pages/recommendation.py")
        st.markdown('</div>', unsafe_allow_html=True)

    with col4:
        st.markdown('<div class="navbar-btn">', unsafe_allow_html=True)
        if st.button("🚨 Fraud Detection"):
            st.switch_page("pages/fraud_detection.py")
        st.markdown('</div>', unsafe_allow_html=True)

    with col5:
        st.markdown('<div class="navbar-btn">', unsafe_allow_html=True)
        if st.button("🚪 Logout"):
            st.session_state.clear()
            st.switch_page("pages/login.py")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="navbar-divider"></div>', unsafe_allow_html=True)