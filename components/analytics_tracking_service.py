import logging
from typing import Any, Dict, Optional

from components.supabase import supabase


logger = logging.getLogger(__name__)


def record_scheme_view(
    scheme_name: str,
    user_id: Optional[str] = None,
    source: str = "app",
) -> bool:
    if not scheme_name:
        return False

    payload = {
        "scheme_name": scheme_name,
        "user_id": user_id,
        "source": source,
    }

    try:
        supabase.table("scheme_views").insert(payload).execute()
        return True
    except Exception as exc:
        logger.info("Scheme view tracking skipped: %s", exc)
        return False


def record_fraud_report(
    message: str,
    result: Dict[str, Any],
    user_id: Optional[str] = None,
) -> bool:
    if not message:
        return False

    payload = {
        "user_id": user_id,
        "message": message,
        "verdict": result.get("verdict", "UNKNOWN"),
        "confidence": result.get("confidence", "Unknown"),
        "reasoning": result.get("reasoning", ""),
    }

    if "flags" in result:
        payload["flags"] = result["flags"]

    try:
        supabase.table("fraud_reports").insert(payload).execute()
        return True
    except Exception as exc:
        logger.info("Fraud report tracking failed: %s", exc)
        return False
