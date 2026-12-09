import base64

from app.clients import supabase_client
from app.config import get_settings

MEDIA_TYPES = {
    b"\xff\xd8\xff": "image/jpeg",
    b"\x89PNG": "image/png",
    b"RIFF": "image/webp",
}


def photo_belongs_to_user(photo_path: str, user_id: str) -> bool:
    return photo_path.split("/", 1)[0] == user_id


def download_photo(photo_path: str) -> bytes:
    bucket = get_settings().selfie_bucket
    return supabase_client().storage.from_(bucket).download(photo_path)


def detect_media_type(photo: bytes) -> str:
    for signature, media_type in MEDIA_TYPES.items():
        if photo.startswith(signature):
            return media_type
    return "image/jpeg"


def image_block(photo: bytes) -> dict:
    return {
        "type": "image",
        "source": {
            "type": "base64",
            "media_type": detect_media_type(photo),
            "data": base64.standard_b64encode(photo).decode("ascii"),
        },
    }
