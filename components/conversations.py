from components.supabase import supabase

# Creating new conversations/chats
def create_conversation(user_id, title="New Chat"):

    response = supabase.table("conversations").insert({
        "user_id": user_id,
        "title": title
    }).execute()

    return response.data[0]["id"]

# Get user conversations/chats
def get_user_conversations(user_id):

    response = supabase.table("conversations")\
        .select("*")\
        .eq("user_id", user_id)\
        .order("created_at", desc=True)\
        .execute()

    return response.data

# Saving messages to particular conversations/chats
def save_message(conversation_id, role, content):

    supabase.table("messages").insert({
        "conversation_id": conversation_id,
        "role": role,
        "content": content
    }).execute()

# Load messages
def load_messages(conversation_id):

    response = supabase.table("messages")\
        .select("*")\
        .eq("conversation_id", conversation_id)\
        .order("created_at")\
        .execute()

    messages = []

    for msg in response.data:
        messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })

    return messages

# Adding chat titles on the sidebar
def update_conversation_title(conversation_id, message):

    # Keep title short
    title = message[:40]

    supabase.table("conversations") \
        .update({"title": title}) \
        .eq("id", conversation_id) \
        .execute()