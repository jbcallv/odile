from app.config import get_settings
from app.services.gemini import generate_image
from app.services.imaging import encode_jpeg
from app.services.storage import public_url, upload_jpeg
from app.site_shots import SITE_SHOTS, shot_prompt


def generate_shot(name: str, shot: dict) -> str | None:
    image = generate_image(shot_prompt(shot), aspect_ratio=shot["aspect_ratio"])
    if image is None:
        return None
    bucket = get_settings().site_bucket
    path = f"brand/{name}.jpg"
    upload_jpeg(bucket, path, encode_jpeg(image))
    return public_url(bucket, path)


def main() -> None:
    for name, shot in SITE_SHOTS.items():
        print(name, generate_shot(name, shot) or "no image returned", flush=True)


if __name__ == "__main__":
    main()
