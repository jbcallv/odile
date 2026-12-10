import logging
from collections.abc import Callable

from PIL import Image

from app.agents.beautician import BEAUTICIAN_SYSTEM, MINIMUM_INTENSITY, PLAN_TOOL, plan_request_text
from app.agents.critic import CRITIC_SYSTEM, REVIEW_TOOL, STEP_STANDARDS, passes, review_rank
from app.config import get_settings
from app.catalog import catalog_lines, load_catalog, product_line
from app.models import AnalysisResponse, Look, Product
from app.portrait_prompts import OCCASION_NAMES, makeup_prompt
from app.services.heavy import heavy_image_work
from app.services.imaging import encode_jpeg, open_image
from app.services.portrait import checked_edit
from app.services.vision import ask_with_tool

logger = logging.getLogger("odile.pipeline")

FIRST_ATTEMPTS = 2
CORRECTION_ROUNDS = 2
SHOWABLE_SCORE = 7
PUSH_HARDER = "The last render was too faint. Apply every step about twice as strongly so each one is obvious at first glance."


CATEGORIES = ("eyes", "cheeks", "lips")


def chosen_products(plan: dict, look: Look) -> dict[str, Product]:
    catalog = load_catalog()
    recommended = {product.category: product for product in look.products}
    picks = plan.get("products") if isinstance(plan.get("products"), dict) else {}
    chosen = {}
    for category in CATEGORIES:
        pick = catalog.get(str(picks.get(category, "")))
        if category in recommended:
            chosen[category] = recommended[category]
        elif pick and pick.category == category:
            chosen[category] = pick
    return chosen


def product_colors_text(products: dict[str, Product]) -> str:
    return " ".join(f"{category.capitalize()}: {product.brand} {product.name} in {product.shade}, color {product.hex}." for category, product in products.items())


def design_plan(portrait: Image.Image, analysis: AnalysisResponse, look: Look) -> dict:
    missing = {category for category in CATEGORIES} - {product.category for product in look.products}
    look_brief = {"name": look.name, "description": look.description, "steps": look.steps, "products": [product_line(product) for product in look.products]}
    findings = [finding.model_dump() for finding in analysis.report.findings]
    text = plan_request_text(look.occasion, look_brief, findings, analysis.quiz.model_dump(), catalog_lines(missing))
    plan = ask_with_tool(BEAUTICIAN_SYSTEM, PLAN_TOOL, [portrait], text)
    plan["intensity"] = max(plan.get("intensity") or 0, MINIMUM_INTENSITY[look.occasion])
    plan["products"] = {category: product.id for category, product in chosen_products(plan, look).items()}
    plan["colors"] = product_colors_text(chosen_products(plan, look))
    return plan


def review(portrait: Image.Image, render: Image.Image, plan: dict, look: Look, quiz: dict) -> dict:
    step = f"This is the {OCCASION_NAMES[look.occasion]} look. {STEP_STANDARDS[look.occasion]}"
    promised = f"The look she was promised: {look.name}: {look.description} Steps: {' '.join(look.steps)}"
    colors = f"The products and their exact colors: {plan.get('colors') or 'not set'}"
    never = f"She never wears: {', '.join(quiz.get('never') or []) or 'nothing listed'}."
    return ask_with_tool(CRITIC_SYSTEM, REVIEW_TOOL, [portrait, render], f"{step}\n{promised}\n{colors}\n{never}")


def apply_plan(portrait: Image.Image, occasion: str, plan: dict, correction: str = "") -> Image.Image | None:
    return checked_edit(makeup_prompt(occasion, plan, correction), portrait, get_settings().look_size, f"look {occasion}")


def attempt(portrait: Image.Image, look: Look, quiz: dict, plan: dict, correction: str) -> tuple[bytes, dict, str] | None:
    render = apply_plan(portrait, look.occasion, plan, correction)
    if render is None:
        return None
    verdict = review(portrait, render, plan, look, quiz)
    logger.warning("look %s review %s", look.occasion, verdict)
    with heavy_image_work:
        encoded = encode_jpeg(render)
    del render
    return encoded, verdict, correction


def attempts(portrait: Image.Image, look: Look, quiz: dict, plan: dict, corrections: list[str], keep: Callable[[tuple, int], None], done: int) -> list[tuple[bytes, dict, str]]:
    results = []
    for correction in corrections:
        result = attempt(portrait, look, quiz, plan, correction)
        if result:
            results.append(result)
            keep(result, done + len(results))
    return results


def strongest_fix(candidates: list[tuple[bytes, dict, str]]) -> str:
    best = max(candidates, key=lambda item: review_rank(item[1]))
    return f"{first_sentences(best[1].get('fix', ''), 2)} {PUSH_HARDER}".strip()


def first_sentences(text: str, count: int) -> str:
    sentences = [sentence.strip() for sentence in text.replace("\n", " ").split(". ") if sentence.strip()]
    return ". ".join(sentences[:count]).rstrip(".") + "." if sentences else ""


def best_render(portrait: Image.Image, look: Look, quiz: dict, plan: dict, keep: Callable[[tuple, int], None]) -> tuple[Image.Image | None, dict | None, int | None]:
    candidates = attempts(portrait, look, quiz, plan, [""] * FIRST_ATTEMPTS, keep, 0)
    for _ in range(CORRECTION_ROUNDS):
        if any(passes(item[1]) for item in candidates):
            break
        correction = strongest_fix(candidates) if candidates else PUSH_HARDER
        candidates += attempts(portrait, look, quiz, plan, [correction], keep, len(candidates))
    same_person = [item for item in candidates if item[1].get("same_person")]
    showable = [item for item in same_person if item[1].get("flattering", 0) >= SHOWABLE_SCORE] or same_person
    if not showable:
        return None, None, None
    chosen = max(showable, key=lambda item: review_rank(item[1]))
    return open_image(chosen[0]), chosen[1], candidates.index(chosen) + 1


def create_look(portrait: Image.Image, analysis: AnalysisResponse, look: Look, keep: Callable[[tuple, int, dict], None]) -> tuple[Image.Image | None, dict, int | None]:
    plan = design_plan(portrait, analysis, look)
    logger.warning("look %s plan %s", look.occasion, plan)
    render, verdict, shown = best_render(portrait, look, analysis.quiz.model_dump(), plan, lambda result, number: keep(result, number, plan))
    return render, {"plan": plan, "review": verdict}, shown
