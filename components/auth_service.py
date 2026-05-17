import bcrypt
from components.supabase import supabase


def signup_user(user_data, profile_data):

    # Check if email already exists
    existing = supabase.table("users") \
        .select("email") \
        .eq("email", user_data["email"]) \
        .execute()

    if existing.data:
        return {"success": False, "message": "Email already registered"}

    # Hash password
    hashed_password = bcrypt.hashpw(
        user_data["password"].encode(),
        bcrypt.gensalt()
    ).decode()

    # Insert into users table
    user_response = supabase.table("users").insert({
        "username": user_data["username"],   # optional display name
        "email": user_data["email"],
        "password_hash": hashed_password
    }).execute()

    if not user_response.data:
        return {"success": False, "message": "User creation failed"}

    user_id = user_response.data[0]["id"]

    # Insert profile
    profile_data["user_id"] = user_id
    supabase.table("profiles").insert(profile_data).execute()

    return {"success": True, "message": "Signup successful"}


def login_user(email, password):

    user_response = supabase.table("users") \
        .select("*") \
        .eq("email", email) \
        .execute()

    if not user_response.data:
        return {"success": False, "message": "Email not registered"}

    user = user_response.data[0]

    # Verify password
    if not bcrypt.checkpw(password.encode(), user["password_hash"].encode()):
        return {"success": False, "message": "Incorrect password"}

    return {"success": True, "user": user}