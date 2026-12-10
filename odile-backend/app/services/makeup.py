import gc
import logging
import threading
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

from app.config import get_settings
from app.makeup_prompts import region_prompt
from app.models import Look, RegionGeometry
from app.services.gemini import generate_image
from app.services.imaging import blend, identity_drift, pixel_box, region_mask, upscale

logger = logging.getLogger("odile.makeup")
REGION_FEATHER = {"lips": 0.006, "eyes": 0.02, "cheeks": 0.05}
IMAGE_WORK = threading.Lock()


def product_names(look: Look, category: str) -> list[str]:
    return [f"{product.brand} {product.name} in {product.shade}" for product in look.products if product.category == category]


def prepare_crop(original: Image.Image, geometry: RegionGeometry) -> Image.Image:
    with IMAGE_WORK:
        return upscale(original.crop(pixel_box(geometry.box, original)))


def keep_makeup_only(crop: Image.Image, edited: Image.Image, region: str, geometry: RegionGeometry) -> Image.Image | None:
    with IMAGE_WORK:
        edited = edited.resize(crop.size, Image.LANCZOS)
        mask = region_mask(geometry, crop.size, REGION_FEATHER[region])
        result = None if identity_drift(crop, edited, mask) > get_settings().identity_drift_limit else blend(crop, edited, mask)
        del edited, mask
        gc.collect()
        return result


def edit_region(original: Image.Image, region: str, geometry: RegionGeometry, look: Look) -> Image.Image | None:
    crop = prepare_crop(original, geometry)
    try:
        edited = generate_image(region_prompt(look.occasion, region, look.colors.model_dump(), product_names(look, region)), crop)
    except Exception:
        logger.exception("render %s failed", region)
        return None
    if edited is None:
        logger.warning("render %s: no image returned", region)
        return None
    result = keep_makeup_only(crop, edited, region, geometry)
    if result is None:
        logger.warning("render %s: rejected, face changed outside the makeup area", region)
    return result


def edit_regions(original: Image.Image, regions: dict[str, RegionGeometry], look: Look) -> dict[str, Image.Image]:
    with ThreadPoolExecutor(max_workers=len(regions)) as pool:
        futures = {region: pool.submit(edit_region, original, region, geometry, look) for region, geometry in regions.items()}
    results = {region: future.result() for region, future in futures.items()}
    return {region: image for region, image in results.items() if image is not None}


def compose_full(original: Image.Image, edits: dict[str, Image.Image], regions: dict[str, RegionGeometry]) -> Image.Image:
    full = original.copy()
    for region, edited in edits.items():
        geometry = regions[region]
        box = pixel_box(geometry.box, original)
        size = (box[2] - box[0], box[3] - box[1])
        mask = region_mask(geometry, size, REGION_FEATHER[region])
        full.paste(edited.resize(size, Image.LANCZOS), box[:2], mask)
    return full
