import json
from functools import lru_cache
from pathlib import Path

from app.models import Product

CATALOG_PATH = Path(__file__).parent / "data" / "products.json"


@lru_cache
def load_catalog() -> dict[str, Product]:
    entries = json.loads(CATALOG_PATH.read_text())
    return {entry["id"]: Product(**entry) for entry in entries}


def catalog_for_prompt() -> list[dict]:
    return [product.model_dump(include={"id", "brand", "name", "category", "shade"}) for product in load_catalog().values()]


def products_by_ids(product_ids: list[str]) -> list[Product]:
    catalog = load_catalog()
    return [catalog[product_id] for product_id in product_ids if product_id in catalog]
