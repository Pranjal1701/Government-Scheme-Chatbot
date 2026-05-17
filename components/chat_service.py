from components.supabase import supabase
from components.conversations import save_message

def save_chat(conversation_id, message, response):

    save_message(conversation_id, "user", message)
    save_message(conversation_id, "assistant", response)