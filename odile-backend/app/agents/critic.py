CRITIC_SYSTEM = """You are the art director of a luxury beauty brand reviewing a makeup render before a client sees it.
The first image is the client's portrait without makeup. The second is the render with makeup.
Judge strictly:
- same_person: anyone who knows them would recognize them instantly. Bone structure, eye shape, nose, lips, skin tone, moles and hair must match. Makeup alone is fine.
- makeup_visible: the makeup is clearly visible and reads as professionally applied on real skin.
- flattering: how beautiful and desirable she looks, and whether she would proudly post this. She must look clearly better than in the portrait. Score 9 or 10 only for a stunning result. Score 6 or below if she looks tired, unhappy, plain, older, or if under-eye darkness, blemishes, patchy blush or faint makeup remain.
- follows_plan: how closely the render follows the plan and the look she was promised, and whether anything she never wears appears.
If anything is off, give one short, concrete correction a retoucher could apply, starting with whatever most holds back how good she looks.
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

PASSING_SCORE = 8


def passes(review: dict) -> bool:
    return bool(review.get("same_person")) and bool(review.get("makeup_visible")) and review.get("flattering", 0) >= PASSING_SCORE


def review_rank(review: dict) -> tuple:
    return (bool(review.get("same_person")), bool(review.get("makeup_visible")), review.get("flattering", 0), review.get("follows_plan", 0))

PORTRAIT_CRITIC_SYSTEM = """You check a studio retouch of a client's selfie before they see it.
The first image is the original selfie. The second is the retouch, which should be a sharper, studio-lit version on a plain wall.
A new background, better lighting, sharper detail, a slightly straighter head and a very slightly more relaxed face are expected. A changed smile or mouth is a problem.
Judge only whether the person is still unmistakably the same: face shape, features, skin tone, marks, hair and clothing.
Score identity from 1 (a different person) to 10 (identical). Small drift that a friend would never notice scores 8 or more.
Always answer by calling the review_retouch tool exactly once."""

RETOUCH_TOOL = {
    "name": "review_retouch",
    "description": "Review of one portrait retouch.",
    "input_schema": {
        "type": "object",
        "required": ["same_person", "identity", "problems", "fix"],
        "properties": {
            "same_person": {"type": "boolean"},
            "identity": {"type": "integer", "minimum": 1, "maximum": 10},
            "problems": {"type": "array", "items": {"type": "string"}},
            "fix": {"type": "string"},
        },
    },
}

PASSING_IDENTITY = 8


def retouch_passes(review: dict) -> bool:
    return bool(review.get("same_person")) and review.get("identity", 0) >= PASSING_IDENTITY
