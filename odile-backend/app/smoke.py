import os
import logging
import threading

from app.agents.beautician import BEAUTICIAN_SYSTEM, PLAN_TOOL, plan_request_text
from app.agents.critic import CRITIC_SYSTEM, REVIEW_TOOL, STEP_STANDARDS
from app.catalog import catalog_lines
from app.config import get_settings
from app.portrait_prompts import change_list
from app.services.imaging import open_image
from app.services.storage import download_file
from app.services.vision import ask_with_tool

logger = logging.getLogger("odile.smoke")

SAMPLE_PHOTO = "brand/look-soft-glam.jpg"
SAMPLE_LOOK = {
    "name": "Warm rose glow",
    "description": "Glowing skin, a warm flush, defined lashes and a glossy rose lip.",
    "steps": ["Even the skin with a skin tint.", "Tap blush on the apples.", "Curl lashes and add mascara.", "Press a glossy rose lip."],
    "products": [],
}


def check_agents() -> None:
    try:
        photo = open_image(download_file(get_settings().site_bucket, SAMPLE_PHOTO))
        text = plan_request_text("soft_glam", SAMPLE_LOOK, [], {"vibe": "Soft glam"}, catalog_lines({"eyes", "cheeks", "lips"}))
        plan = ask_with_tool(BEAUTICIAN_SYSTEM, PLAN_TOOL, [photo], text)
        changes = change_list(plan.get("visible_changes"))
        logger.warning("smoke beautician ok: %s fields, %s visible changes, products %s", len(plan), len(changes), plan.get("products"))
        review = ask_with_tool(CRITIC_SYSTEM, REVIEW_TOOL, [photo, photo], f"This is the soft glam look. {STEP_STANDARDS['soft_glam']}")
        logger.warning("smoke critic ok: flattering %s, fix %s", review.get("flattering"), review.get("fix"))
    except Exception:
        logger.exception("smoke check failed")


def check_agents_in_background() -> None:
    if os.environ.get("SMOKE_CHECK"):
        threading.Thread(target=check_agents, daemon=True).start()
