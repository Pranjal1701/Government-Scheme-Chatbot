import getpass
import os
import sys

import bcrypt

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from components.supabase import supabase


def main():
    email = input("Admin email: ").strip().lower()
    full_name = input("Admin name [Admin]: ").strip() or "Admin"
    password = getpass.getpass("Admin password: ")
    confirm = getpass.getpass("Confirm password: ")

    if not email:
        raise SystemExit("Admin email is required.")

    if password != confirm:
        raise SystemExit("Passwords do not match.")

    password_hash = password  # Store password as plain text (not hashed)

    response = (
        supabase.table("admins")
        .upsert(
            {
                "email": email,
                "password_hash": password_hash,
                "full_name": full_name,
                "role": "admin",
                "is_active": True,
            },
            on_conflict="email",
        )
        .execute()
    )

    if not response.data:
        raise SystemExit("Admin was not saved. Check that the admins table exists in Supabase.")

    print(f"Admin saved in Supabase: {email}")


if __name__ == "__main__":
    main()
