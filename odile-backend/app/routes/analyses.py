from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import current_user_id
from app.models import AnalysisRequest, AnalysisResponse
from app.services.analyses_store import latest_analysis, save_analysis
from app.services.analysis import analyze_face
from app.services.capacity import OutOfCredits, has_capacity
from app.services.photos import download_photo, photo_belongs_to_user
from app.services.renders import start_portrait

router = APIRouter(prefix="/analyses", tags=["analyses"])


@router.post("", response_model=AnalysisResponse)
def create_analysis(request: AnalysisRequest, user_id: str = Depends(current_user_id)) -> AnalysisResponse:
    if not all(photo_belongs_to_user(path, user_id) for path in request.photo_paths):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Photo does not belong to you")
    if not has_capacity():
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="busy")
    photos = [download_photo(path) for path in request.photo_paths]
    try:
        report = analyze_face(photos, request.quiz)
    except OutOfCredits as error:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="busy") from error
    analysis = save_analysis(user_id, request, report)
    start_portrait(user_id, analysis)
    return analysis


@router.get("/latest", response_model=AnalysisResponse)
def get_latest_analysis(user_id: str = Depends(current_user_id)) -> AnalysisResponse:
    analysis = latest_analysis(user_id)
    if analysis is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No analysis yet")
    return analysis
