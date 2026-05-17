import os
import pickle
from collections import Counter
from functools import lru_cache
from typing import Any, Dict, Iterable, List

from components.supabase import supabase


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class AdminDashboardService:
    def __init__(self):
        self.errors: List[str] = []

    def fetch_table(
        self,
        table_name: str,
        limit: int = 1000,
        order_by: str | None = None,
        desc: bool = True,
    ) -> List[Dict[str, Any]]:
        try:
            query = supabase.table(table_name).select("*")
            if order_by:
                query = query.order(order_by, desc=desc)
            response = query.limit(limit).execute()
            return response.data or []
        except Exception as exc:
            self.errors.append(f"{table_name}: {exc}")
            return []

    def count_table(self, table_name: str) -> int:
        try:
            response = supabase.table(table_name).select("*", count="exact").limit(1).execute()
            if response.count is not None:
                return int(response.count)
        except Exception:
            pass

        return len(self.fetch_table(table_name, limit=1000))

    def get_dashboard_payload(self) -> Dict[str, Any]:
        payload = {
            "users": self.fetch_table("users", limit=2000, order_by="created_at"),
            "profiles": self.fetch_table("profiles", limit=2000, order_by="created_at"),
            "conversations": self.fetch_table("conversations", limit=2000, order_by="created_at"),
            "messages": self.fetch_table("messages", limit=4000, order_by="created_at"),
            "scheme_views": self.fetch_table("scheme_views", limit=4000, order_by="created_at"),
            "fraud_reports": self.fetch_table("fraud_reports", limit=1000, order_by="created_at"),
        }
        payload["kpis"] = self.build_kpis(payload)
        payload["popular_schemes"] = self.get_popular_schemes(payload, top_n=12)
        payload["errors"] = self.errors
        return payload

    def build_kpis(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        fraud_reports = payload["fraud_reports"]
        risky_reports = [
            row
            for row in fraud_reports
            if str(row.get("verdict", "")).upper() in {"SUSPICIOUS", "FRAUD"}
        ]
        unique_states = {
            str(profile.get("state", "")).strip()
            for profile in payload["profiles"]
            if profile.get("state")
        }

        return {
            "total_users": len(payload["users"]),
            "profiles": len(payload["profiles"]),
            "conversations": len(payload["conversations"]),
            "messages": len(payload["messages"]),
            "scheme_views": len(payload["scheme_views"]),
            "fraud_reports": len(fraud_reports),
            "risky_reports": len(risky_reports),
            "states": len(unique_states),
        }

    def get_popular_schemes(
        self,
        payload: Dict[str, Any],
        top_n: int = 10,
    ) -> List[Dict[str, Any]]:
        view_counter = Counter()

        for row in payload.get("scheme_views", []):
            scheme_name = _first_present(row, ["scheme_name", "scheme", "title", "name"])
            if scheme_name:
                view_counter[str(scheme_name).strip()] += 1

        source = "scheme_views"
        if not view_counter:
            source = "message_mentions"
            view_counter = count_scheme_mentions(
                [row.get("content", "") for row in payload.get("messages", [])]
            )

        return [
            {"scheme_name": name, "views": count, "source": source}
            for name, count in view_counter.most_common(top_n)
        ]


def _first_present(row: Dict[str, Any], keys: Iterable[str]) -> Any:
    for key in keys:
        value = row.get(key)
        if value not in (None, ""):
            return value
    return None


@lru_cache(maxsize=1)
def load_scheme_names() -> List[str]:
    paths = [
        os.path.join(PROJECT_ROOT, "vector_store", "documents.pkl"),
    ]

    scheme_names = set()
    for path in paths:
        if not os.path.exists(path):
            continue
        try:
            with open(path, "rb") as file:
                documents = pickle.load(file)
        except Exception:
            continue

        for document in documents:
            if isinstance(document, dict) and document.get("scheme_name"):
                scheme_names.add(str(document["scheme_name"]).strip())

    return sorted(scheme_names, key=len, reverse=True)


def count_scheme_mentions(messages: Iterable[str]) -> Counter:
    scheme_names = load_scheme_names()
    counter = Counter()

    normalized_schemes = [
        (scheme_name, scheme_name.lower())
        for scheme_name in scheme_names
        if len(scheme_name) >= 6
    ]

    for message in messages:
        text = str(message or "").lower()
        if not text:
            continue
        for scheme_name, normalized_name in normalized_schemes:
            if normalized_name in text:
                counter[scheme_name] += 1

    return counter
