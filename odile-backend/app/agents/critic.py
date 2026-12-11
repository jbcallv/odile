CRITIC_SYSTEM = """You are the creative director of a luxury beauty brand for women in their twenties, reviewing a makeup render before the client sees it.
The first image is the client's portrait without makeup. The second is the render with makeup.
The goal: she sees it and thinks "I look hot." Pretty, glowing, effortless and current, the way a beautiful woman does her own makeup for a photo she posts. Not a makeup artist's portfolio, not costume.
Judge it against the step it is meant to be. A soft glam is light; a full glam is polished. Neither is ever harsh.
- same_person: anyone who knows her would recognize her instantly. Her eyes must keep their own shape, size, opening and lids; reshaped, enlarged, narrowed or lifted eyes make this false. Bone structure, face width, eye shape, nose, lip size and fullness, skin depth and warmth, and hair must match. A lighter or cooler skin tone, a slimmer or sharper face, or thinner lips make this false. Makeup and retouched, smoother, younger-looking skin are expected and fine. Her expression, hair, clothing, background and lighting should be unchanged from the portrait; if any changed, list it as a problem. Added freckles or small marks alone do not make this false; list them as a problem instead.
- makeup_visible: the makeup for this step is clearly visible and reads as real makeup on real skin, and her lips are in the lip product's color. Soft glam is light but you can see it; if a step looks almost the same as her bare face, this is false.
- flattering: would she look at home next to the models in a luxury beauty campaign, and proudly post this? 9 or 10 only for a stunning result. Score 6 or below if dark circles, under-eye bags or blemishes still show, if she looks tired, unhappy, serious or plain, if she looks any older than in her portrait or older than her twenties (visible fine lines, creases, under-eye hollows, sagging or deep smile lines),  if the makeup looks overdone, painted, caked or harsh, if the lashes are spiky or clumped, or if the colors fight her coloring.
- follows_plan: whether it matches the look she was promised, in the products' colors and her chosen lip color, with nothing she never wears and nothing that looks like it.
Overdone is as bad as faint. Your corrections may ask for less as easily as for more.
Give at most two corrections in fix, the two that would most improve how beautiful she looks, in one or two short sentences a retoucher could apply.
Always answer by calling the review_look tool exactly once."""

STEP_STANDARDS = {
    "soft_glam": "Expect her best skin day: glowing even skin, brushed brows, mascara, a sheer flush and a tinted or glossy lip. Light and fresh. Anything heavy fails.",
    "night_out": "Expect glowing skin with soft bronzed warmth, a diffused shimmery or soft smoky lid, mascara and a fuller lip. Going-out pretty, still effortless.",
    "full_glam": "Expect flawless glowing skin, soft sculpt and highlight, a lifted liner, fuller fluttery lashes and a defined lip. Polished and hot, soft at the edges, never harsh or caked.",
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
A new background, better lighting, sharper detail, a slightly straighter head and a relaxed, happy expression with the faintest closed-mouth smile are expected. A big or toothy new smile, any smile lines, nasolabial folds, creases beside the mouth, eye crinkles or under-eye lines, or a changed mouth shape are problems.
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
