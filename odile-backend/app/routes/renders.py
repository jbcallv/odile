from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import current_user_id
from app.models import LookAccess, RenderRequest, RenderResponse
from app.services.analyses_store import analysis_for_user
from app.services.renders import find_look, render_look, start_portrait
from app.services.trial import look_access, look_is_locked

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


@router.get("/{analysis_id}", response_model=LookAccess)
def read_access(analysis_id: str, user_id: str = Depends(current_user_id)) -> LookAccess:
    analysis = analysis_for_user(analysis_id, user_id)
    if analysis is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found")
    access = look_access(user_id, analysis_id)
    if access.portrait_url is None:
        start_portrait(user_id, analysis)
    return access
