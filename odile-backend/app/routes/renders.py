from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import current_user_id
from app.models import RenderRequest, RenderResponse
from app.services.analyses_store import analysis_for_user
from app.services.renders import find_look, render_look
from app.services.trial import look_is_locked

router = APIRouter(prefix="/renders", tags=["renders"])


@router.post("", response_model=RenderResponse)
def create_render(request: RenderRequest, user_id: str = Depends(current_user_id)) -> RenderResponse:
    analysis = analysis_for_user(request.analysis_id, user_id)
    if analysis is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found")
    look = find_look(analysis, request.occasion)
    if look is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Look not found")
    if look_is_locked(user_id, request.analysis_id, request.occasion):
        raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="Look locked")
    return render_look(user_id, analysis, look, request)
