from fastapi import APIRouter, Header, HTTPException, Request, status

from app.services.orders_store import mark_order_paid
from app.services.payments import parse_webhook_event

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/stripe")
async def stripe_webhook(request: Request, stripe_signature: str = Header(alias="Stripe-Signature")) -> dict:
    payload = await request.body()
    try:
        event = parse_webhook_event(payload, stripe_signature)
    except Exception as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid signature") from error
    if event["type"] == "checkout.session.completed":
        mark_order_paid(event["data"]["object"]["id"])
    return {"received": True}
