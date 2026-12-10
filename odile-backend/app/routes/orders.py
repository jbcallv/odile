from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import current_user_id
from app.models import CheckoutRequest, CheckoutResponse, OrderResponse
from app.services.orders_store import create_order, latest_order
from app.services.payments import create_checkout_session

router = APIRouter(tags=["orders"])


@router.post("/checkout", response_model=CheckoutResponse)
def start_checkout(request: CheckoutRequest, user_id: str = Depends(current_user_id)) -> CheckoutResponse:
    if request.tier == "look" and not (request.analysis_id and request.occasion):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Choose a look to unlock")
    session = create_checkout_session(user_id, request)
    create_order(user_id, request, session.id)
    return CheckoutResponse(url=session.url)


@router.get("/orders/latest", response_model=OrderResponse)
def get_latest_order(user_id: str = Depends(current_user_id)) -> OrderResponse:
    order = latest_order(user_id)
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No orders yet")
    return order
