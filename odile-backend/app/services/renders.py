import gc

from app.config import get_settings
from app.models import AnalysisResponse, Look, RegionRender, RenderRequest, RenderResponse
from app.services.imaging import encode_jpeg
from app.services.look_pipeline import create_look
from app.services.portrait import base_portrait
from app.services.renders_store import save_render, saved_renders
from app.services.storage import signed_url, upload_jpeg


def find_look(analysis: AnalysisResponse, occasion: str) -> Look | None:
    return next((look for look in analysis.report.looks if look.occasion == occasion), None)


def render_path(user_id: str, analysis_id: str, occasion: str, region: str) -> str:
    return f"{user_id}/{analysis_id}/v{get_settings().render_version}-{occasion}-{region}.jpg"


def to_response(occasion: str, rows: list[dict]) -> RenderResponse:
    bucket = get_settings().render_bucket
    full = next((row for row in rows if row["region"] == "full"), None)
    regions = [
        RegionRender(region=row["region"], url=signed_url(bucket, row["path"]), box=row["box"])
        for row in rows
        if row["region"] != "full"
    ]
    return RenderResponse(occasion=occasion, full_url=signed_url(bucket, full["path"]) if full else None, regions=regions)


def store_render(user_id: str, request: RenderRequest, region: str, image, box, details: dict | None = None) -> None:
    path = render_path(user_id, request.analysis_id, request.occasion, region)
    upload_jpeg(get_settings().render_bucket, path, encode_jpeg(image))
    save_render(user_id, request.analysis_id, request.occasion, region, path, box, details)


def render_look(user_id: str, analysis: AnalysisResponse, look: Look, request: RenderRequest) -> RenderResponse:
    cached = saved_renders(request.analysis_id, request.occasion)
    if cached:
        return to_response(request.occasion, cached)
    made_up, details = create_look(base_portrait(user_id, analysis), analysis, look)
    if made_up is None:
        return RenderResponse(occasion=request.occasion, full_url=None, regions=[])
    store_render(user_id, request, "full", made_up, None, details)
    del made_up
    gc.collect()
    return to_response(request.occasion, saved_renders(request.analysis_id, request.occasion))
