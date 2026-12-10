import gc

from app.config import get_settings
from app.models import AnalysisResponse, Look, RegionRender, RenderRequest, RenderResponse
from app.services.imaging import encode_jpeg, pixel_box
from app.services.portrait import base_portrait, made_up_portrait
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


def store_render(user_id: str, request: RenderRequest, region: str, image, box) -> None:
    path = render_path(user_id, request.analysis_id, request.occasion, region)
    upload_jpeg(get_settings().render_bucket, path, encode_jpeg(image))
    save_render(user_id, request.analysis_id, request.occasion, region, path, box)


def store_crops(user_id: str, request: RenderRequest, made_up) -> None:
    for region, geometry in request.regions.items():
        store_render(user_id, request, region, made_up.crop(pixel_box(geometry.box, made_up)), geometry.box)


def render_look(user_id: str, analysis: AnalysisResponse, look: Look, request: RenderRequest) -> RenderResponse:
    cached = saved_renders(request.analysis_id, request.occasion)
    if cached:
        return to_response(request.occasion, cached)
    made_up = made_up_portrait(base_portrait(user_id, analysis), look)
    if made_up is None:
        return RenderResponse(occasion=request.occasion, full_url=None, regions=[])
    store_crops(user_id, request, made_up)
    store_render(user_id, request, "full", made_up, None)
    del made_up
    gc.collect()
    return to_response(request.occasion, saved_renders(request.analysis_id, request.occasion))
