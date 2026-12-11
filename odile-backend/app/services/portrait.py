import logging
import threading
from typing import Callable

import numpy as np
from PIL import Image, ImageFilter

from app.agents.critic import PORTRAIT_CRITIC_SYSTEM, RETOUCH_TOOL, retouch_passes
from app.config import get_settings
from app.models import AnalysisResponse
from app.portrait_prompts import PORTRAIT_PROMPT
from app.services.gemini import generate_image
from app.services.heavy import heavy_image_work
from app.services.imaging import encode_jpeg, open_image
from app.services.photos import download_photo
from app.services.storage import download_file, signed_url, upload_jpeg
from app.services.studio import studio_portrait
from app.services.capacity import OutOfCredits
from app.services.vision import ask_with_tool

logger = logging.getLogger("odile.portrait")

RATIOS = {"1:1": 1, "2:3": 2 / 3, "3:2": 3 / 2, "3:4": 3 / 4, "4:3": 4 / 3, "4:5": 4 / 5, "5:4": 5 / 4, "9:16": 9 / 16, "16:9": 16 / 9}
LIKENESS_EDGE = 128
FACE_SIZE = (96, 106)
ATTEMPTS = 2
PORTRAIT_RATIO = "3:4"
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


def face_crop(image: Image.Image) -> np.ndarray:
    box = (round(image.width * 0.25), round(image.height * 0.2), round(image.width * 0.75), round(image.height * 0.75))
    face = np.asarray(image.crop(box).convert("L").resize(FACE_SIZE, Image.BILINEAR).filter(ImageFilter.GaussianBlur(2)), dtype=np.float32)
    return (face - face.mean()) / (face.std() + 1e-6)


def face_gap(first: Image.Image, second: Image.Image) -> float:
    return float(np.abs(face_crop(first) - face_crop(second)).mean()) * 50


def checked_edit(prompt: str, source: Image.Image, image_size: str, label: str, measure: Callable = likeness_gap, limit: float | None = None) -> Image.Image | None:
    limit = limit if limit is not None else get_settings().likeness_limit
    for attempt in range(1, ATTEMPTS + 1):
        try:
            result = generate_image(prompt, source, aspect_ratio=nearest_ratio(source), image_size=image_size)
        except OutOfCredits:
            raise
        except Exception:
            logger.exception("%s attempt %s failed", label, attempt)
            continue
        if result is None:
            logger.warning("%s attempt %s returned no image", label, attempt)
            continue
        with heavy_image_work:
            result = match_shape(result, source)
            gap = measure(source, result)
        logger.warning("%s attempt %s likeness gap %.1f", label, attempt, gap)
        if gap <= limit:
            return result
    return None


def portrait_path(user_id: str, analysis_id: str) -> str:
    return f"{user_id}/{analysis_id}/portrait-v{get_settings().portrait_version}.jpg"


def saved_portrait(path: str) -> Image.Image | None:
    data = download_file(get_settings().render_bucket, path)
    return open_image(data) if data else None


def studio_version(selfie: Image.Image) -> Image.Image:
    with heavy_image_work:
        result, wall_name = studio_portrait(np.asarray(selfie))
    logger.warning("portrait on %s wall", wall_name)
    return Image.fromarray(result)


def retouch_review(selfie: Image.Image, portrait: Image.Image) -> dict:
    return ask_with_tool(PORTRAIT_CRITIC_SYSTEM, RETOUCH_TOOL, [selfie, portrait], "Compare the retouch with the original selfie.")


def retouch_attempt(selfie: Image.Image, correction: str, attempt: int) -> tuple[Image.Image, dict] | None:
    prompt = f"{PORTRAIT_PROMPT} Corrections from the last attempt: {correction}" if correction else PORTRAIT_PROMPT
    try:
        result = generate_image(prompt, selfie, aspect_ratio=PORTRAIT_RATIO, image_size=get_settings().portrait_size)
    except OutOfCredits:
        raise
    except Exception:
        logger.exception("portrait attempt %s failed", attempt)
        return None
    if result is None:
        logger.warning("portrait attempt %s returned no image", attempt)
        return None
    review = retouch_review(selfie, result)
    logger.warning("portrait attempt %s review %s", attempt, review)
    return result, review


def retouched_portrait(selfie: Image.Image) -> Image.Image | None:
    candidates = []
    correction = ""
    for attempt in range(1, ATTEMPTS + 1):
        outcome = retouch_attempt(selfie, correction, attempt)
        if outcome is None:
            continue
        candidates.append(outcome)
        if retouch_passes(outcome[1]):
            break
        correction = outcome[1].get("fix", "")
    recognizable = [item for item in candidates if item[1].get("same_person")]
    if not recognizable:
        return None
    return max(recognizable, key=lambda item: item[1].get("identity", 0))[0]


def make_portrait(analysis: AnalysisResponse, path: str) -> Image.Image:
    selfie = open_image(download_photo(analysis.photo_paths[0]))
    portrait = retouched_portrait(selfie) or studio_version(selfie)
    upload_jpeg(get_settings().render_bucket, path, encode_jpeg(portrait))
    return portrait


def base_portrait(user_id: str, analysis: AnalysisResponse) -> Image.Image:
    path = portrait_path(user_id, analysis.id)
    lock = portrait_locks.setdefault(path, threading.Lock())
    with lock:
        return saved_portrait(path) or make_portrait(analysis, path)



def portrait_url(user_id: str, analysis_id: str) -> str | None:
    try:
        return signed_url(get_settings().render_bucket, portrait_path(user_id, analysis_id))
    except Exception:
        return None
