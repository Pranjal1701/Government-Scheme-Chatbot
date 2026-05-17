from components.supabase import supabase

data = supabase.table("users").select("*").execute()
print(data)