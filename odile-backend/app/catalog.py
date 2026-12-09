import json
from functools import lru_cache
from pathlib import Path

from app.config import get_settings
from app.models import Product

CATALOG_PATH = Path(__file__).parent / "data" / "products.json"


def default_image_url(product_id: str) -> str:
    settings = get_settings()
    return f"{settings.supabase_url}/storage/v1/object/public/{settings.site_bucket}/products/{product_id}.jpg"


def with_image(entry: dict) -> Product:
    return Product(**{**entry, "image_url": entry.get("image_url") or default_image_url(entry["id"])})


@lru_cache
def load_catalog() -> dict[str, Product]:
    entries = json.loads(CATALOG_PATH.read_text())
    return {entry["id"]: with_image(entry) for entry in entries}


def catalog_for_prompt() -> list[dict]:
    return [product.model_dump(include={"id", "brand", "name", "category", "shade"}) for product in load_catalog().values()]


def products_by_ids(product_ids: list[str]) -> list[Product]:
    catalog = load_catalog()
    return [catalog[product_id] for product_id in product_ids if product_id in catalog]
