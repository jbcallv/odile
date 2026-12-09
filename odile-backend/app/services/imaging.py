import io

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

UPSCALE_EDGE = 2048


def open_image(data: bytes) -> Image.Image:
    return ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert("RGB")


def encode_jpeg(image: Image.Image) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=92)
    return buffer.getvalue()


def pixel_box(box: list[float], image: Image.Image) -> tuple[int, int, int, int]:
    left, top, width, height = box
    return (
        round(left * image.width),
        round(top * image.height),
        round((left + width) * image.width),
        round((top + height) * image.height),
    )


def upscale(image: Image.Image) -> Image.Image:
    scale = UPSCALE_EDGE / max(image.size)
    if scale <= 1:
        return image
    return image.resize((round(image.width * scale), round(image.height * scale)), Image.LANCZOS)


def to_crop_points(polygon: list[list[float]], box: list[float], size: tuple[int, int]) -> list[tuple[float, float]]:
    left, top, width, height = box
    return [((x - left) / width * size[0], (y - top) / height * size[1]) for x, y in polygon]


def region_mask(geometry, size: tuple[int, int], feather: float) -> Image.Image:
    mask = Image.new("L", size, 0)
    draw = ImageDraw.Draw(mask)
    for polygon in geometry.masks:
        draw.polygon(to_crop_points(polygon, geometry.box, size), fill=255)
    for polygon in geometry.holes:
        draw.polygon(to_crop_points(polygon, geometry.box, size), fill=0)
    return mask.filter(ImageFilter.GaussianBlur(feather * max(size)))


DRIFT_EDGE = 512


def shrink(image: Image.Image) -> Image.Image:
    scale = DRIFT_EDGE / max(image.size)
    if scale >= 1:
        return image
    return image.resize((round(image.width * scale), round(image.height * scale)), Image.BILINEAR)


def identity_drift(original: Image.Image, edited: Image.Image, mask: Image.Image) -> float:
    outside = np.asarray(shrink(mask)) < 8
    difference = np.abs(np.asarray(shrink(original), dtype=np.int16) - np.asarray(shrink(edited), dtype=np.int16)).mean(axis=2)
    return float(difference[outside].mean()) if outside.any() else 0.0


def blend(original: Image.Image, edited: Image.Image, mask: Image.Image) -> Image.Image:
    return Image.composite(edited, original, mask)
