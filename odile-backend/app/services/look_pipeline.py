import logging

from PIL import Image

from app.agents.beautician import BEAUTICIAN_SYSTEM, PLAN_TOOL, plan_request_text
from app.agents.critic import CRITIC_SYSTEM, REVIEW_TOOL, passes, review_rank
from app.config import get_settings
from app.models import AnalysisResponse, Look
from app.portrait_prompts import makeup_prompt
from app.services.portrait import checked_edit
from app.services.vision import ask_with_tool

logger = logging.getLogger("odile.pipeline")


def product_names(look: Look) -> list[str]:
    return [f"{product.brand} {product.name} in {product.shade}" for product in look.products]


def design_plan(portrait: Image.Image, analysis: AnalysisResponse, look: Look) -> dict:
    look_brief = {"name": look.name, "description": look.description, "colors": look.colors.model_dump(), "products": product_names(look)}
    findings = [finding.model_dump() for finding in analysis.report.findings]
    return ask_with_tool(BEAUTICIAN_SYSTEM, PLAN_TOOL, [portrait], plan_request_text(look.occasion, look_brief, findings))


def review(portrait: Image.Image, render: Image.Image, plan: dict) -> dict:
    return ask_with_tool(CRITIC_SYSTEM, REVIEW_TOOL, [portrait, render], f"The plan:\n{plan}")


def apply_plan(portrait: Image.Image, occasion: str, plan: dict, correction: str = "") -> Image.Image | None:
    return checked_edit(makeup_prompt(occasion, plan, correction), portrait, get_settings().look_size, f"look {occasion}")


def best_render(portrait: Image.Image, occasion: str, plan: dict) -> tuple[Image.Image | None, dict | None]:
    candidates = []
    correction = ""
    for attempt in range(2):
        render = apply_plan(portrait, occasion, plan, correction)
        if render is None:
            continue
        verdict = review(portrait, render, plan)
        logger.warning("look %s attempt %s review %s", occasion, attempt + 1, verdict)
        candidates.append((render, verdict))
        if passes(verdict):
            break
        correction = verdict.get("fix", "")
    acceptable = [item for item in candidates if item[1].get("same_person")]
    if not acceptable:
        return None, None
    return max(acceptable, key=lambda item: review_rank(item[1]))


def create_look(portrait: Image.Image, analysis: AnalysisResponse, look: Look) -> tuple[Image.Image | None, dict]:
    plan = design_plan(portrait, analysis, look)
    logger.warning("look %s plan %s", look.occasion, plan)
    render, verdict = best_render(portrait, look.occasion, plan)
    return render, {"plan": plan, "review": verdict}
