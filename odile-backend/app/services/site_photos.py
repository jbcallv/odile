import logging
import threading

from app.clients import supabase_client
from app.config import get_settings
from app.services.gemini import generate_image
import io

from PIL import Image

from app.services.imaging import encode_jpeg, open_image
from app.services.storage import download_file
from app.services.storage import public_url, upload_jpeg
from app.site_shots import SITE_SHOTS, shot_prompt

logger = logging.getLogger("odile.site_photos")
BRAND_FOLDER = "brand"
VARIANT_WIDTHS = (640, 1280)


def existing_photos() -> set[str]:
    entries = supabase_client().storage.from_(get_settings().site_bucket).list(BRAND_FOLDER, {"limit": 500})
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


def variant_path(name: str, width: int) -> str:
    return f"{BRAND_FOLDER}/w{width}/{name}.jpg"


def existing_variants(width: int) -> set[str]:
    entries = supabase_client().storage.from_(get_settings().site_bucket).list(f"{BRAND_FOLDER}/w{width}", {"limit": 500})
    return {entry["name"].removesuffix(".jpg") for entry in entries}


def small_jpeg(image: Image.Image, width: int) -> bytes:
    copy = image.convert("RGB")
    copy.thumbnail((width, width * 3), Image.LANCZOS)
    buffer = io.BytesIO()
    copy.save(buffer, format="JPEG", quality=78, optimize=True, progressive=True)
    return buffer.getvalue()


def make_variants(name: str, widths: list[int]) -> None:
    bucket = get_settings().site_bucket
    image = open_image(download_file(bucket, f"{BRAND_FOLDER}/{name}.jpg"))
    for width in widths:
        upload_jpeg(bucket, variant_path(name, width), small_jpeg(image, width), cache_seconds=31536000)


def seed_variants(forced: set[str]) -> None:
    names = existing_photos() - {f"w{width}" for width in VARIANT_WIDTHS}
    have = {width: existing_variants(width) for width in VARIANT_WIDTHS}
    for name in sorted(names):
        widths = [width for width in VARIANT_WIDTHS if name not in have[width] or name in forced]
        if not widths:
            continue
        try:
            make_variants(name, widths)
        except Exception:
            logger.exception("site photo %s variants failed", name)
    logger.warning("site photo variants ready")


def seed_photos() -> None:
    made = set(photos_to_make())
    for name in sorted(made):
        try:
            make_photo(name)
        except Exception:
            logger.exception("site photo %s failed", name)
    seed_variants(made)


def seed_in_background() -> None:
    settings = get_settings()
    if settings.seed_site_photos:
        threading.Thread(target=seed_photos, daemon=True).start()
