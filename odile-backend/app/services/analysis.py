import json
import logging

from app.catalog import catalog_for_prompt, product_colors, products_by_ids
from app.clients import anthropic_client
from app.config import get_settings
from app.services.capacity import guarded
from app.models import Finding, Look, LookColors, QuizAnswers, Report
from app.prompts import REPORT_TOOL, SYSTEM_PROMPT, build_user_text
from app.services.photos import image_block


logger = logging.getLogger("odile.analysis")
REPORT_ATTEMPTS = 3


def is_complete(report: dict) -> bool:
    return all(structured(report.get(key)) for key in ("summary", "findings", "looks"))


def request_report(photos: list[bytes], quiz: QuizAnswers) -> dict:
    report = ask_for_report(photos, quiz)
    if not report or not is_complete(report):
        raise ValueError("The model did not return a complete report")
    return report


def ask_for_report(photos: list[bytes], quiz: QuizAnswers) -> dict | None:
    content = [image_block(photo) for photo in photos]
    content.append({"type": "text", "text": build_user_text(quiz.model_dump(), catalog_for_prompt())})
    message = guarded(lambda: anthropic_client().messages.create(
        model=get_settings().anthropic_model,
        max_tokens=12000,
        system=SYSTEM_PROMPT,
        tools=[REPORT_TOOL],
        tool_choice={"type": "auto"},
        messages=[{"role": "user", "content": content}],
    ))
    reports = [block.input for block in message.content if block.type == "tool_use"]
    return reports[0] if reports else None


def structured(value):
    if isinstance(value, str):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value
    return value


def build_look(raw_look: dict) -> Look:
    raw_look = structured(raw_look)
    products = products_by_ids(structured(raw_look.get("product_ids")) or [])
    colors = {**(structured(raw_look.get("colors")) or {}), **product_colors(products)}
    return Look(
        occasion=raw_look["occasion"],
        name=raw_look["name"],
        description=raw_look["description"],
        steps=structured(raw_look.get("steps")) or [],
        colors=LookColors(**colors),
        products=products,
    )


def build_report(raw_report: dict) -> Report:
    return Report(
        summary=raw_report["summary"],
        findings=[Finding(**structured(finding)) for finding in structured(raw_report["findings"])],
        looks=[build_look(look) for look in structured(raw_report["looks"])],
    )


def analyze_face(photos: list[bytes], quiz: QuizAnswers) -> Report:
    for attempt in range(1, REPORT_ATTEMPTS + 1):
        try:
            return build_report(request_report(photos, quiz))
        except (ValueError, TypeError, KeyError, AttributeError) as error:
            logger.warning("report attempt %s unusable: %s", attempt, error)
            if attempt == REPORT_ATTEMPTS:
                raise
