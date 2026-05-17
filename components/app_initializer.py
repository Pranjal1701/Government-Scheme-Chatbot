from components.chatbot import GovernmentChatbot
from components.language_handler import LanguageHandler
from components.tts_handler import TTSHandler
import streamlit as st


def initialize_app():

    if "chatbot" not in st.session_state:
        st.session_state.chatbot = GovernmentChatbot()

    if "language_handler" not in st.session_state:
        st.session_state.language_handler = LanguageHandler()

    if "tts_handler" not in st.session_state:
        st.session_state.tts_handler = TTSHandler()

    if "selected_language" not in st.session_state:
        st.session_state.selected_language = "en"