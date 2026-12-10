import base64

from PIL import Image

from app.clients import anthropic_client
from app.services.capacity import guarded
from app.config import get_settings
from app.services.imaging import encode_jpeg

VISION_EDGE = 1568


def vision_block(image: Image.Image) -> dict:
    scale = min(1, VISION_EDGE / max(image.size))
    small = image.resize((round(image.width * scale), round(image.height * scale)), Image.LANCZOS) if scale < 1 else image
    data = base64.standard_b64encode(encode_jpeg(small)).decode("ascii")
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": data}}


def ask_with_tool(system: str, tool: dict, images: list[Image.Image], text: str) -> dict:
    content = [vision_block(image) for image in images] + [{"type": "text", "text": text}]
    message = guarded(lambda: anthropic_client().messages.create(
        model=get_settings().anthropic_model,
        max_tokens=2000,
        system=system,
        tools=[tool],
        tool_choice={"type": "auto"},
        messages=[{"role": "user", "content": content}],
    ))
    answers = [block.input for block in message.content if block.type == "tool_use"]
    if not answers:
        raise ValueError(f"The model did not call {tool['name']}")
    return answers[0]
