from concurrent.futures import ThreadPoolExecutor

from PIL import Image

from app.config import get_settings
from app.makeup_prompts import region_prompt
from app.models import Look, RegionGeometry
from app.services.gemini import generate_image
from app.services.imaging import blend, identity_drift, pixel_box, region_mask, upscale

REGION_FEATHER = {"lips": 0.006, "eyes": 0.02, "cheeks": 0.05}


def product_names(look: Look, category: str) -> list[str]:
    return [f"{product.brand} {product.name} in {product.shade}" for product in look.products if product.category == category]


def edit_region(original: Image.Image, region: str, geometry: RegionGeometry, look: Look) -> Image.Image | None:
    crop = upscale(original.crop(pixel_box(geometry.box, original)))
    edited = generate_image(region_prompt(region, look.colors.model_dump(), product_names(look, region)), crop)
    if edited is None:
        return None
    edited = edited.resize(crop.size, Image.LANCZOS)
    mask = region_mask(geometry, crop.size, REGION_FEATHER[region])
    if identity_drift(crop, edited, mask) > get_settings().identity_drift_limit:
        return None
    return blend(crop, edited, mask)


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
