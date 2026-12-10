from app.clients import supabase_client
from app.models import FULL_TIERS, CheckoutRequest, OrderResponse
from app.services.comps import is_comped


def create_order(user_id: str, request: CheckoutRequest, session_id: str) -> None:
    row = {
        "user_id": user_id,
        "tier": request.tier,
        "analysis_id": request.analysis_id,
        "occasion": request.occasion,
        "stripe_session_id": session_id,
    }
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
    result = (
        supabase_client()
        .table("orders")
        .select("id")
        .eq("user_id", user_id)
        .eq("status", "paid")
        .in_("tier", list(FULL_TIERS))
        .limit(1)
        .execute()
    )
    return bool(result.data) or is_comped(user_id)


def purchased_occasions(user_id: str, analysis_id: str) -> set[str]:
    result = (
        supabase_client()
        .table("orders")
        .select("occasion")
        .eq("user_id", user_id)
        .eq("analysis_id", analysis_id)
        .eq("tier", "look")
        .eq("status", "paid")
        .execute()
    )
    return {row["occasion"] for row in result.data if row.get("occasion")}
