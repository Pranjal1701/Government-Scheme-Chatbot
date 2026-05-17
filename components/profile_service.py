from components.supabase import supabase

def get_profile(user_id):
    response = supabase.table("profiles") \
        .select("*") \
        .eq("user_id", user_id) \
        .single() \
        .execute()

    return response.data