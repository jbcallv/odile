import logging
from collections.abc import Callable

from PIL import Image

from app.agents.beautician import BEAUTICIAN_SYSTEM, MINIMUM_INTENSITY, PLAN_TOOL, plan_request_text
from app.agents.critic import CRITIC_SYSTEM, REVIEW_TOOL, passes, review_rank
from app.config import get_settings
from app.models import AnalysisResponse, Look
from app.portrait_prompts import makeup_prompt
from app.services.heavy import heavy_image_work
from app.services.imaging import encode_jpeg, open_image
from app.services.portrait import checked_edit
from app.services.vision import ask_with_tool

logger = logging.getLogger("odile.pipeline")

FIRST_ATTEMPTS = 2
CORRECTION_ROUNDS = 2
SHOWABLE_SCORE = 7
PUSH_HARDER = "The last render was too faint. Apply every step about twice as strongly so each one is obvious at first glance."


def product_names(look: Look) -> list[str]:
    return [f"{product.brand} {product.name} in {product.shade}" for product in look.products]


def design_plan(portrait: Image.Image, analysis: AnalysisResponse, look: Look) -> dict:
    look_brief = {"name": look.name, "description": look.description, "steps": look.steps, "colors": look.colors.model_dump(), "products": product_names(look)}
    findings = [finding.model_dump() for finding in analysis.report.findings]
    text = plan_request_text(look.occasion, look_brief, findings, analysis.quiz.model_dump())
    plan = ask_with_tool(BEAUTICIAN_SYSTEM, PLAN_TOOL, [portrait], text)
    plan["intensity"] = max(plan.get("intensity") or 0, MINIMUM_INTENSITY[look.occasion])
    return plan


def review(portrait: Image.Image, render: Image.Image, plan: dict, look: Look, quiz: dict) -> dict:
    promised = f"The look she was promised: {look.name}: {look.description} Steps: {' '.join(look.steps)}"
    never = f"She never wears: {', '.join(quiz.get('never') or []) or 'nothing listed'}."
    return ask_with_tool(CRITIC_SYSTEM, REVIEW_TOOL, [portrait, render], f"{promised}\n{never}\nThe plan:\n{plan}")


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
    return f"{best[1].get('fix', '')} {PUSH_HARDER}".strip()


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
