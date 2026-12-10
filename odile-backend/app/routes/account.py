from fastapi import APIRouter, Depends

from app.auth import current_user_id
from app.services.account import delete_account

router = APIRouter(tags=["account"])


@router.delete("/me")
def remove_me(user_id: str = Depends(current_user_id)) -> dict:
    delete_account(user_id)
    return {"deleted": True}
