from app.clients import stripe_api
from app.config import get_settings
from app.models import Tier

TIER_NAMES = {
    "designed": "Odile · Designed by our team",
    "consultation": "Odile · Private consultation",
}


def tier_price_cents(tier: Tier) -> int:
    settings = get_settings()
    return settings.designed_price_cents if tier == "designed" else settings.consultation_price_cents


def create_checkout_session(user_id: str, tier: Tier):
    settings = get_settings()
    return stripe_api().checkout.Session.create(
        mode="payment",
        client_reference_id=user_id,
        metadata={"tier": tier},
        line_items=[
            {
                "quantity": 1,
                "price_data": {
                    "currency": settings.currency,
                    "unit_amount": tier_price_cents(tier),
                    "product_data": {"name": TIER_NAMES[tier]},
                },
            }
        ],
        success_url=f"{settings.frontend_url}/app/order?tier={tier}",
        cancel_url=f"{settings.frontend_url}/app/tiers",
    )


def parse_webhook_event(payload: bytes, signature: str):
    return stripe_api().Webhook.construct_event(payload, signature, get_settings().stripe_webhook_secret)
