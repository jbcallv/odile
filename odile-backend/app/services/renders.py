import gc
import logging
from uuid import uuid4

from app.catalog import products_by_ids
from app.config import get_settings
from app.models import AnalysisResponse, Look, RegionRender, RenderRequest, RenderResponse
from app.services.imaging import encode_jpeg
from app.services.capacity import has_capacity
from app.services.jobs import job_state, start_job
from app.services.look_pipeline import create_look
from app.services.portrait import base_portrait, portrait_url
from app.services.renders_store import mark_attempt_shown, save_attempt, save_render, saved_renders
from app.services.storage import signed_url, upload_jpeg

logger = logging.getLogger("odile.renders")
DISPLAY_SIZE = 1600


def find_look(analysis: AnalysisResponse, occasion: str) -> Look | None:
    return next((look for look in analysis.report.looks if look.occasion == occasion), None)


def render_path(user_id: str, analysis_id: str, occasion: str, region: str) -> str:
    return f"{user_id}/{analysis_id}/v{get_settings().render_version}-{occasion}-{region}.jpg"


def job_key(analysis_id: str, occasion: str) -> str:
    return f"{analysis_id}:{occasion}"


def painted_products(full: dict | None, look: Look | None) -> list:
    picks = ((full or {}).get("details") or {}).get("plan", {}).get("products") or {}
    painted = products_by_ids(list(picks.values())) if isinstance(picks, dict) else []
    recommended = look.products if look else []
    return recommended + [product for product in painted if product.id not in {item.id for item in recommended}]


def to_response(user_id: str, analysis_id: str, occasion: str, status: str, rows: list[dict], look: Look | None = None) -> RenderResponse:
    bucket = get_settings().render_bucket
    full = next((row for row in rows if row["region"] == "full"), None)
    regions = [
        RegionRender(region=row["region"], url=signed_url(bucket, row["path"]), box=row["box"])
        for row in rows
        if row["region"] != "full"
    ]
    return RenderResponse(
        occasion=occasion,
        status=status,
        full_url=signed_url(bucket, full["path"]) if full else None,
        display_url=display_url(full["path"]) if full else None,
        portrait_url=portrait_url(user_id, analysis_id) if full else None,
        regions=regions,
        products=painted_products(full, look) if full else [],
    )


def display_path(path: str) -> str:
    return path.removesuffix(".jpg") + "-display.jpg"


def display_jpeg(image) -> bytes:
    copy = image.copy()
    copy.thumbnail((DISPLAY_SIZE, DISPLAY_SIZE))
    return encode_jpeg(copy)


def display_url(path: str) -> str | None:
    try:
        return signed_url(get_settings().render_bucket, display_path(path))
    except Exception:
        return None


def store_render(user_id: str, request: RenderRequest, region: str, image, box, details: dict | None = None) -> None:
    path = render_path(user_id, request.analysis_id, request.occasion, region)
    upload_jpeg(get_settings().render_bucket, path, encode_jpeg(image))
    if region == "full":
        upload_jpeg(get_settings().render_bucket, display_path(path), display_jpeg(image))
    save_render(user_id, request.analysis_id, request.occasion, region, path, box, details)


def attempt_path(user_id: str, analysis_id: str, occasion: str, run_tag: str, attempt: int) -> str:
    return f"{user_id}/{analysis_id}/attempts/v{get_settings().render_version}-{occasion}-{run_tag}-{attempt}.jpg"


def keep_attempt(user_id: str, request: RenderRequest, run_tag: str, result: tuple, number: int, plan: dict) -> None:
    encoded, review, correction = result
    try:
        path = attempt_path(user_id, request.analysis_id, request.occasion, run_tag, number)
        upload_jpeg(get_settings().render_bucket, path, encoded)
        entry = {"attempt": number, "review": review, "correction": correction}
        save_attempt(user_id, request.analysis_id, request.occasion, entry, path, plan)
    except Exception:
        logger.exception("could not keep attempt %s", number)


def make_look(user_id: str, analysis: AnalysisResponse, look: Look, request: RenderRequest) -> bool:
    run_tag = uuid4().hex[:8]
    keep = lambda result, number, plan: keep_attempt(user_id, request, run_tag, result, number, plan)
    made_up, details, shown = create_look(base_portrait(user_id, analysis), analysis, look, keep)
    if shown:
        mark_attempt_shown(request.analysis_id, request.occasion, shown, run_tag)
    if made_up is None:
        return False
    store_render(user_id, request, "full", made_up, None, details)
    del made_up
    gc.collect()
    return True


def render_look(user_id: str, analysis: AnalysisResponse, look: Look, request: RenderRequest) -> RenderResponse:
    cached = saved_renders(request.analysis_id, request.occasion)
    if cached:
        return to_response(user_id, request.analysis_id, request.occasion, "done", cached, look)
    key = job_key(request.analysis_id, request.occasion)
    state = job_state(key)
    if state == "pending":
        return to_response(user_id, request.analysis_id, request.occasion, "pending", [])
    if not has_capacity():
        return to_response(user_id, request.analysis_id, request.occasion, "busy", [])
    if state == "failed" and not request.retry:
        return to_response(user_id, request.analysis_id, request.occasion, "failed", [])
    start_job(key, lambda: make_look(user_id, analysis, look, request))
    return to_response(user_id, request.analysis_id, request.occasion, "pending", [])


def start_portrait(user_id: str, analysis: AnalysisResponse) -> None:
    start_job(f"{analysis.id}:portrait", lambda: base_portrait(user_id, analysis) is not None)
