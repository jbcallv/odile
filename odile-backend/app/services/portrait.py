import logging
import threading

import numpy as np
from PIL import Image, ImageFilter

from app.config import get_settings
from app.models import AnalysisResponse, Look
from app.portrait_prompts import PORTRAIT_PROMPT, look_prompt
from app.services.gemini import generate_image
from app.services.imaging import encode_jpeg, open_image
from app.services.photos import download_photo
from app.services.storage import download_file, upload_jpeg

logger = logging.getLogger("odile.portrait")

RATIOS = {"1:1": 1, "2:3": 2 / 3, "3:2": 3 / 2, "3:4": 3 / 4, "4:3": 4 / 3, "4:5": 4 / 5, "5:4": 5 / 4, "9:16": 9 / 16, "16:9": 16 / 9}
LIKENESS_EDGE = 128
ATTEMPTS = 2
portrait_locks: dict[str, threading.Lock] = {}


def nearest_ratio(image: Image.Image) -> str:
    ratio = image.width / image.height
    return min(RATIOS, key=lambda name: abs(RATIOS[name] - ratio))


def match_shape(result: Image.Image, reference: Image.Image) -> Image.Image:
    height = result.height
    width = round(height * reference.width / reference.height)
    return result.resize((width, height), Image.LANCZOS)


def likeness_gap(first: Image.Image, second: Image.Image) -> float:
    size = (LIKENESS_EDGE, round(LIKENESS_EDGE * first.height / first.width))
    small = [np.asarray(image.convert("L").resize(size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(2)), dtype=np.int16) for image in (first, second)]
    return float(np.abs(small[0] - small[1]).mean())


PORTRAIT_RATIO = "3:4"


def checked_edit(prompt: str, source: Image.Image, image_size: str, label: str) -> Image.Image | None:
    for attempt in range(1, ATTEMPTS + 1):
        try:
            result = generate_image(prompt, source, aspect_ratio=nearest_ratio(source), image_size=image_size)
        except Exception:
            logger.exception("%s attempt %s failed", label, attempt)
            continue
        if result is None:
            logger.warning("%s attempt %s returned no image", label, attempt)
            continue
        result = match_shape(result, source)
        gap = likeness_gap(source, result)
        logger.warning("%s attempt %s likeness gap %.1f", label, attempt, gap)
        if gap <= get_settings().likeness_limit:
            return result
    return None


def portrait_path(user_id: str, analysis_id: str) -> str:
    return f"{user_id}/{analysis_id}/portrait-v{get_settings().render_version}.jpg"


def saved_portrait(path: str) -> Image.Image | None:
    data = download_file(get_settings().render_bucket, path)
    return open_image(data) if data else None


def posed_portrait(selfie: Image.Image) -> Image.Image | None:
    for attempt in range(1, ATTEMPTS + 1):
        try:
            result = generate_image(PORTRAIT_PROMPT, selfie, aspect_ratio=PORTRAIT_RATIO, image_size=get_settings().portrait_size)
        except Exception:
            logger.exception("portrait attempt %s failed", attempt)
            continue
        if result is not None:
            return result
        logger.warning("portrait attempt %s returned no image", attempt)
    return None


def make_portrait(analysis: AnalysisResponse, path: str) -> Image.Image:
    selfie = open_image(download_photo(analysis.photo_paths[0]))
    portrait = posed_portrait(selfie) or selfie
    upload_jpeg(get_settings().render_bucket, path, encode_jpeg(portrait))
    return portrait


def base_portrait(user_id: str, analysis: AnalysisResponse) -> Image.Image:
    path = portrait_path(user_id, analysis.id)
    lock = portrait_locks.setdefault(path, threading.Lock())
    with lock:
        return saved_portrait(path) or make_portrait(analysis, path)


def product_names(look: Look) -> list[str]:
    return [f"{product.brand} {product.name} in {product.shade}" for product in look.products]


def made_up_portrait(portrait: Image.Image, look: Look) -> Image.Image | None:
    prompt = look_prompt(look.occasion, look.colors.model_dump(), product_names(look))
    return checked_edit(prompt, portrait, get_settings().look_size, f"look {look.occasion}")
