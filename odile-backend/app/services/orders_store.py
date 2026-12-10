from app.clients import supabase_client
from app.models import OrderResponse, Tier


def create_order(user_id: str, tier: Tier, analysis_id: str | None, session_id: str) -> None:
    row = {"user_id": user_id, "tier": tier, "analysis_id": analysis_id, "stripe_session_id": session_id}
    supabase_client().table("orders").insert(row).execute()


def mark_order_paid(session_id: str) -> None:
    supabase_client().table("orders").update({"status": "paid"}).eq("stripe_session_id", session_id).execute()


def latest_order(user_id: str) -> OrderResponse | None:
    result = (
        supabase_client()
        .table("orders")
        .select("id, tier, status, created_at")
        .eq("user_id", user_id)
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )
    return OrderResponse(**result.data[0]) if result.data else None


def has_paid_order(user_id: str) -> bool:
    result = supabase_client().table("orders").select("id").eq("user_id", user_id).eq("status", "paid").limit(1).execute()
    return bool(result.data)
