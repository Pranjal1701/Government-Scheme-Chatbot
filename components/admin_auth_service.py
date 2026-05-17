import logging
from typing import Any, Dict

import bcrypt

from components.supabase import supabase


logger = logging.getLogger(__name__)


def _check_password(password: str, password_hash: str) -> bool:
    # Simple plain text comparison (no hashing)
    return password == password_hash


def login_admin(email: str, password: str) -> Dict[str, Any]:
    if not email or not password:
        return {"success": False, "message": "Email and password are required."}

    normalized_email = email.strip().lower()

    try:
        response = (
            supabase.table("admins")
            .select("*")
            .eq("email", normalized_email)
            .limit(1)
            .execute()
        )
    except Exception as exc:
        logger.info("Admin table lookup failed: %s", exc)
        return {
            "success": False,
            "message": (
                "Supabase admins table is not ready. "
                "Run scripts/admin_supabase_schema.sql in Supabase SQL Editor."
            ),
        }

    admin_rows = response.data or []
    if not admin_rows:
        return {"success": False, "message": "Invalid admin credentials."}

    admin = admin_rows[0]
    if admin.get("is_active") is False:
        return {"success": False, "message": "This admin account is disabled."}

    password_hash = admin.get("password_hash", "")
    if not password_hash or not _check_password(password, password_hash):
        return {"success": False, "message": "Invalid admin credentials."}

    return {"success": True, "admin": {**admin, "source": "supabase"}}
