import base64
import logging
import threading
import time
from datetime import datetime, timezone

from app.clients import supabase_client
from app.config import get_settings
from app.models import AnalysisResponse, QuizAnswers
from app.services.analysis import analyze_face
from app.services.imaging import encode_jpeg, open_image
from app.services.jobs import hold_awake
from app.services.look_pipeline import create_look
from app.services.portrait import retouched_portrait, studio_version
from app.services.storage import download_file, upload_jpeg

logger = logging.getLogger("odile.bench")

POLL_SECONDS = 30
LINK_SECONDS = 7 * 24 * 3600


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def link(path: str) -> str:
    return supabase_client().storage.from_(get_settings().render_bucket).create_signed_url(path, LINK_SECONDS)["signedUrl"]


def result_path(case_id: str, stage: str, attempt: int | None) -> str:
    if stage == "portrait":
        return f"bench/{case_id}/p{get_settings().portrait_version}-portrait-0.jpg"
    return f"bench/{case_id}/v{get_settings().render_version}-{stage}-{attempt or 0}.jpg"


def save_result(case_id: str, stage: str, encoded: bytes, attempt: int | None = None, review: dict | None = None, plan: dict | None = None) -> None:
    path = result_path(case_id, stage, attempt)
    upload_jpeg(get_settings().render_bucket, path, encoded)
    row = {"case_id": case_id, "stage": stage, "attempt": attempt, "path": path, "url": link(path), "review": review, "plan": plan, "version": get_settings().render_version}
    supabase_client().table("bench_results").insert(row).execute()


def mark_shown(case_id: str, stage: str, attempt: int) -> None:
    supabase_client().table("bench_results").update({"shown": True}).eq("case_id", case_id).eq("stage", stage).eq("attempt", attempt).execute()


def update_case(case_id: str, values: dict) -> None:
    supabase_client().table("bench_cases").update(values).eq("id", case_id).execute()


def earlier_portrait(case: dict) -> bytes | None:
    if not case.get("image_path"):
        return None
    cases = supabase_client().table("bench_cases").select("id").eq("image_path", case["image_path"]).neq("id", case["id"]).execute().data
    if not cases:
        return None
    rows = supabase_client().table("bench_results").select("path").eq("stage", "portrait").like("path", f"%/p{get_settings().portrait_version}-portrait-0.jpg").in_("case_id", [row["id"] for row in cases]).order("created_at", desc=True).limit(1).execute().data
    return download_file(get_settings().render_bucket, rows[0]["path"]) if rows else None


def case_portrait(case: dict, selfie) -> bytes:
    reused = earlier_portrait(case)
    if reused:
        logger.warning("bench %s reusing earlier portrait", case["label"])
        return reused
    return encode_jpeg(retouched_portrait(selfie) or studio_version(selfie))


def run_case(case: dict) -> str:
    case_id = case["id"]
    photo = base64.b64decode(case["image_b64"]) if case.get("image_b64") else download_file(case["image_bucket"], case["image_path"])
    quiz = QuizAnswers(**{key: value for key, value in (case.get("quiz") or {}).items() if key in QuizAnswers.model_fields})
    report = analyze_face([photo], quiz)
    update_case(case_id, {"report": report.model_dump()})
    analysis = AnalysisResponse(id=case_id, created_at=case["created_at"], photo_paths=[], quiz=quiz, report=report)
    selfie = open_image(photo)
    encoded = case_portrait(case, selfie)
    portrait = open_image(encoded)
    save_result(case_id, "portrait", encoded)
    missing = 0
    for look in report.looks:
        keep = lambda result, number, plan, stage=look.occasion: save_result(case_id, stage, result[0], number, result[1], plan)
        _, _, shown = create_look(portrait, analysis, look, keep)
        if shown:
            mark_shown(case_id, look.occasion, shown)
        else:
            missing += 1
    return "partial" if missing else "done"


def next_case() -> dict | None:
    result = supabase_client().table("bench_cases").select("*").eq("status", "queued").order("created_at").limit(1).execute()
    return result.data[0] if result.data else None


def poll_forever() -> None:
    while True:
        try:
            case = next_case()
            if case:
                update_case(case["id"], {"status": "running"})
                logger.warning("bench case %s started", case["label"])
                hold_awake(1)
                try:
                    status = run_case(case)
                    update_case(case["id"], {"status": status, "finished_at": now()})
                except Exception as error:
                    logger.exception("bench case %s failed", case["label"])
                    update_case(case["id"], {"status": "failed", "error": str(error)[:500], "finished_at": now()})
                finally:
                    hold_awake(-1)
                continue
        except Exception:
            logger.exception("bench poll failed")
        time.sleep(POLL_SECONDS)


def bench_in_background() -> None:
    threading.Thread(target=poll_forever, daemon=True).start()
