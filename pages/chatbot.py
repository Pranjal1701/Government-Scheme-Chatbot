import streamlit as st
from components.chatbot import GovernmentChatbot
from components.language_handler import LanguageHandler
from components.ui_components import render_header, render_sidebar
from components.ui_components import render_chat_interface
from components.ui_components import render_welcome_message
from components.tts_handler import TTSHandler
from components.chat_service import save_chat
from components.navbar import render_navbar

# NEW
from components.conversations import (
    create_conversation,
    get_user_conversations,
    load_messages
)
from components.conversations import update_conversation_title
from components.navbar import render_navbar

st.set_page_config(page_title="Empower Chatbot", page_icon="🏛️", layout="wide")

# 🔐 Protect Page (Require Login)
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.switch_page("pages/login.py")

def main():
    render_navbar()
    st.sidebar.header("Rural Chatbot")


    # Initialize chatbot
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = GovernmentChatbot()

    if 'language_handler' not in st.session_state:
        st.session_state.language_handler = LanguageHandler()

    if 'tts_handler' not in st.session_state:
        st.session_state.tts_handler = TTSHandler()

    if 'selected_language' not in st.session_state:
        st.session_state.selected_language = 'en'


    # Refresh knowledge base button
    if st.sidebar.button("🔄 Refresh Knowledge Base"):
        import subprocess
        with st.spinner("Updating FAISS index..."):
            result = subprocess.run(
                ["python", "scripts/embed_pdfs.py"],
                capture_output=True,
                text=True
            )
            st.success("✅ Knowledge base updated successfully!")
            st.text(result.stdout)

    # Initialize conversation
    if "current_conversation" not in st.session_state:
        conversations = get_user_conversations(st.session_state.user_id)
        if conversations:
            st.session_state.current_conversation = conversations[0]["id"]
            st.session_state.messages = load_messages(conversations[0]["id"])
        else:
            conv_id = create_conversation(st.session_state.user_id)
            st.session_state.current_conversation = conv_id
            st.session_state.messages = []
    
    # -----------------------------
    # Conversation Sidebar
    # -----------------------------
    st.sidebar.subheader("💬 Conversations")
    if st.sidebar.button("➕ New Chat"):
        conv_id = create_conversation(st.session_state.user_id)
        st.session_state.current_conversation = conv_id
        st.session_state.messages = []
        st.rerun()
    conversations = get_user_conversations(st.session_state.user_id)

    for conv in conversations:
        if st.sidebar.button(conv["title"], key=conv["id"]):
            st.session_state.current_conversation = conv["id"]
            st.session_state.messages = load_messages(conv["id"])
            st.rerun()
    # -----------------------------


    # UI
    render_header()
    render_sidebar()
    render_welcome_message()
    
    # 👇 Modified Chat Interface Call
    render_chat_interface_with_db()


# 🔥 Custom Wrapper to Inject DB Save Logic
def render_chat_interface_with_db():

    chat_container = st.container()

    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    st.markdown("---")

    prompt = st.chat_input("Ask about government schemes...")

    if prompt:
        # Add user message
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.spinner("Analyzing documents..."):
            response = st.session_state.chatbot.generate_answer(prompt)

        # Add assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        # 🔥 SAVE TO DATABASE
        #save_chat(st.session_state.user_id, prompt, response)
        save_chat(
            st.session_state.current_conversation,
            prompt,
            response
        )
        
        st.rerun()


if __name__ == "__main__":
    main()