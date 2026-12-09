from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import current_user_id
from app.models import AnalysisRequest, AnalysisResponse
from app.services.analyses_store import latest_analysis, save_analysis
from app.services.analysis import analyze_face
from app.services.photos import download_photo, photo_belongs_to_user

router = APIRouter(prefix="/analyses", tags=["analyses"])


@router.post("", response_model=AnalysisResponse)
def create_analysis(request: AnalysisRequest, user_id: str = Depends(current_user_id)) -> AnalysisResponse:
    if not all(photo_belongs_to_user(path, user_id) for path in request.photo_paths):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Photo does not belong to you")
    photos = [download_photo(path) for path in request.photo_paths]
    report = analyze_face(photos, request.quiz)
    return save_analysis(user_id, request, report)


@router.get("/latest", response_model=AnalysisResponse)
def get_latest_analysis(user_id: str = Depends(current_user_id)) -> AnalysisResponse:
    analysis = latest_analysis(user_id)
    if analysis is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No analysis yet")
    return analysis
