CRITIC_SYSTEM = """You are the art director of a luxury beauty brand reviewing a makeup render before a client sees it.
The first image is the client's portrait without makeup. The second is the render with makeup.
Judge strictly:
- same_person: anyone who knows them would recognize them instantly. Bone structure, eye shape, nose, lips, skin tone, moles and hair must match. Makeup alone is fine.
- makeup_visible: the makeup is clearly visible and reads as professionally applied on real skin.
- flattering: how good they look, as a top makeup artist would rate it.
- follows_plan: how closely the render follows the plan.
If anything is off, give one short, concrete correction a retoucher could apply.
Always answer by calling the review_look tool exactly once."""

REVIEW_TOOL = {
    "name": "review_look",
    "description": "Review of one makeup render.",
    "input_schema": {
        "type": "object",
        "required": ["same_person", "makeup_visible", "flattering", "follows_plan", "problems", "fix"],
        "properties": {
            "same_person": {"type": "boolean"},
            "makeup_visible": {"type": "boolean"},
            "flattering": {"type": "integer", "minimum": 1, "maximum": 10},
            "follows_plan": {"type": "integer", "minimum": 1, "maximum": 10},
            "problems": {"type": "array", "items": {"type": "string"}},
            "fix": {"type": "string"},
        },
    },
}

PASSING_SCORE = 7


def passes(review: dict) -> bool:
    return review["same_person"] and review["makeup_visible"] and review["flattering"] >= PASSING_SCORE


def review_rank(review: dict) -> tuple:
    return (review["same_person"], review["makeup_visible"], review["flattering"], review["follows_plan"])
