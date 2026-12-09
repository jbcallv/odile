import logging
import threading

from app.clients import supabase_client
from app.config import get_settings
from app.services.gemini import generate_image
from app.services.imaging import encode_jpeg
from app.services.storage import public_url, upload_jpeg
from app.site_shots import SITE_SHOTS, shot_prompt

logger = logging.getLogger("odile.site_photos")
BRAND_FOLDER = "brand"


def existing_photos() -> set[str]:
    entries = supabase_client().storage.from_(get_settings().site_bucket).list(BRAND_FOLDER)
    return {entry["name"].removesuffix(".jpg") for entry in entries}


def forced_photos() -> set[str]:
    return {name.strip() for name in get_settings().site_photos_regenerate.split(",") if name.strip()}


def photos_to_make() -> list[str]:
    missing = set(SITE_SHOTS) - existing_photos()
    return sorted(missing | (forced_photos() & set(SITE_SHOTS)))


def make_photo(name: str) -> None:
    shot = SITE_SHOTS[name]
    image = generate_image(shot_prompt(shot), aspect_ratio=shot["aspect_ratio"])
    if image is None:
        logger.warning("site photo %s: no image returned", name)
        return
    bucket = get_settings().site_bucket
    path = f"{BRAND_FOLDER}/{name}.jpg"
    upload_jpeg(bucket, path, encode_jpeg(image))
    logger.warning("site photo %s ready: %s", name, public_url(bucket, path))


def seed_photos() -> None:
    for name in photos_to_make():
        try:
            make_photo(name)
        except Exception:
            logger.exception("site photo %s failed", name)


def seed_in_background() -> None:
    settings = get_settings()
    if settings.seed_site_photos and settings.gemini_api_key:
        threading.Thread(target=seed_photos, daemon=True).start()
