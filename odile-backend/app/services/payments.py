from app.clients import stripe_api
from app.config import get_settings
from app.models import CheckoutRequest
from app.portrait_prompts import OCCASION_NAMES

TIER_NAMES = {
    "designed": "Odile · Designed by our team",
    "consultation": "Odile · Private consultation",
}


def tier_price_cents(tier: str) -> int:
    settings = get_settings()
    return {"look": settings.look_price_cents, "designed": settings.designed_price_cents}.get(tier, settings.consultation_price_cents)


def product_name(request: CheckoutRequest) -> str:
    if request.tier == "look":
        return f"Odile · {OCCASION_NAMES[request.occasion].capitalize()} look"
    return TIER_NAMES[request.tier]


def return_urls(request: CheckoutRequest) -> tuple[str, str]:
    base = get_settings().frontend_url
    if request.tier == "look":
        return f"{base}/app/looks?look={request.occasion}&paid=1", f"{base}/app/looks?look={request.occasion}"
    return f"{base}/app/order?tier={request.tier}", f"{base}/app/tiers"


def create_checkout_session(user_id: str, request: CheckoutRequest):
    settings = get_settings()
    success_url, cancel_url = return_urls(request)
    return stripe_api().checkout.Session.create(
        mode="payment",
        allow_promotion_codes=True,
        client_reference_id=user_id,
        metadata={"tier": request.tier, "analysis_id": request.analysis_id or "", "occasion": request.occasion or ""},
        line_items=[
            {
                "quantity": 1,
                "price_data": {
                    "currency": settings.currency,
                    "unit_amount": tier_price_cents(request.tier),
                    "product_data": {"name": product_name(request)},
                },
            }
        ],
        success_url=success_url,
        cancel_url=cancel_url,
    )


def parse_webhook_event(payload: bytes, signature: str):
    return stripe_api().Webhook.construct_event(payload, signature, get_settings().stripe_webhook_secret)
