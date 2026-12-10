import io

from google.genai import types
from PIL import Image

from app.clients import gemini_client
from app.config import get_settings
from app.services.capacity import guarded


def image_part(image: Image.Image) -> types.Part:
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return types.Part.from_bytes(data=buffer.getvalue(), mime_type="image/png")


def first_image(response) -> Image.Image | None:
    for candidate in response.candidates or []:
        for part in candidate.content.parts or []:
            if part.inline_data and part.inline_data.data:
                return Image.open(io.BytesIO(part.inline_data.data)).convert("RGB")
    return None


def generate_image(
    prompt: str, source: Image.Image | None = None, aspect_ratio: str | None = None, image_size: str | None = None
) -> Image.Image | None:
    settings = get_settings()
    contents = [image_part(source), prompt] if source else [prompt]
    size = image_size or settings.render_size
    image_config = types.ImageConfig(image_size=size, aspect_ratio=aspect_ratio) if aspect_ratio else types.ImageConfig(image_size=size)
    response = guarded(
        lambda: gemini_client().models.generate_content(
            model=settings.gemini_image_model,
            contents=contents,
            config=types.GenerateContentConfig(response_modalities=["IMAGE"], image_config=image_config),
        )
    )
    return first_image(response)
