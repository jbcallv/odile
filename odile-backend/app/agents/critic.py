CRITIC_SYSTEM = """You are the art director of a luxury beauty brand reviewing a makeup render before a client sees it.
The first image is the client's portrait without makeup. The second is the render with makeup.
Judge it against the step it is meant to be. A soft glam should not be judged like a full glam, and the reverse.
- same_person: anyone who knows her would recognize her instantly. Bone structure, face width, eye shape, nose, lip size and fullness, skin depth and warmth, and hair must match. A lighter or cooler skin tone, a slimmer or sharper face, thinner lips, a lost smile, or freckles and moles that are not in the portrait all make this false. Makeup alone is fine.
- makeup_visible: the makeup for this step is clearly visible and reads as professionally applied on real skin.
- flattering: how beautiful and desirable she looks, and whether she would proudly post this. She must look clearly better than in the portrait. Score 9 or 10 only for a stunning result. Score 6 or below if she looks tired, plain or older, or the makeup is too faint for this step.
- follows_plan: whether the render matches the look she was promised, at this step's level, in the products' exact colors, with nothing she never wears.
Freckles and beauty marks are part of her face; never count them against the render. Small marks that the base has softened are fine. Judge the makeup, not her skin.
Give at most two corrections in fix, the two that would most improve how good she looks, in one or two short sentences a retoucher could apply.
Always answer by calling the review_look tool exactly once."""

STEP_STANDARDS = {
    "soft_glam": "Expect even, glowing skin, a visible warm flush, defined lashes, a soft wash of shadow and a glossy or blurred lip. It should read as clearly done but light, not dramatic.",
    "night_out": "Expect a sculpted, bronzed face, a clearly smoky or shimmery eye with full lashes, and a juicy or blurred lip. It should read as going-out makeup at a glance.",
    "full_glam": "Expect flawless skin, obvious contour and highlight, a sharp lifted wing, dramatic lashes and a defined, overlined lip. It should read as full glam at a glance.",
}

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
