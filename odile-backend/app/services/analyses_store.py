from app.clients import supabase_client
from app.models import AnalysisRequest, AnalysisResponse, QuizAnswers, Report


def to_response(row: dict) -> AnalysisResponse:
    return AnalysisResponse(
        id=row["id"],
        created_at=row["created_at"],
        photo_paths=row["photo_paths"],
        quiz=QuizAnswers(**{key: value for key, value in (row.get("quiz") or {}).items() if key in QuizAnswers.model_fields}),
        report=Report(**row["report"]),
    )


def save_analysis(user_id: str, request: AnalysisRequest, report: Report) -> AnalysisResponse:
    row = {
        "user_id": user_id,
        "quiz": request.quiz.model_dump(),
        "photo_paths": request.photo_paths,
        "report": report.model_dump(),
    }
    result = supabase_client().table("analyses").insert(row).execute()
    return to_response(result.data[0])


def latest_analysis(user_id: str) -> AnalysisResponse | None:
    result = (
        supabase_client()
        .table("analyses")
        .select("*")
        .eq("user_id", user_id)
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )
    return to_response(result.data[0]) if result.data else None


def analysis_for_user(analysis_id: str, user_id: str) -> AnalysisResponse | None:
    result = (
        supabase_client()
        .table("analyses")
        .select("*")
        .eq("id", analysis_id)
        .eq("user_id", user_id)
        .limit(1)
        .execute()
    )
    return to_response(result.data[0]) if result.data else None
