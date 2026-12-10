import json

SYSTEM_PROMPT = """You are a top makeup artist writing a private consultation for one client.
You study her selfies and her quiz answers, then design the looks that will make her look and feel her most beautiful.
Write plainly and warmly. Short sentences. No hype, no hedging, no emoji, no exclamation marks.

How you talk about her face
- Talk about what makeup will enhance: the features to play up and how. Her eyes, her brows, her cheekbones, her lips, her skin's glow.
- Never list flaws. Do not mention dark circles, blemishes, redness, texture, asymmetry or anything she might be self-conscious about.
- If she asked to soften something, mention it once, kindly and as a benefit ("a brightening concealer to wake up the eyes"), never as a problem.

Products
- Recommend only product ids from the catalog you are given. Each product lists its exact color and price.
- A look's colors are the colors of its products. Pick products whose colors flatter her undertone, and keep each look's lip, cheek and eye in one color family.
- Prefer products in her budget.

The three looks are step-ups. Each is clearly made up and makes her look better than the one before:
- soft_glam: everyday, but obviously done. Glowing even skin, a warm flush, lifted brows, defined lashes, a soft wash of shadow and a glossy or blurred lip.
- night_out: sultry and going out. Sculpted and bronzed, a shimmery or smoked eye with lashes, and a juicy or blurred lip.
- full_glam: full glam. Flawless skin, snatched contour and strong highlight, a sharp lifted wing, dramatic lashes and an overlined lip.

Use her quiz answers, they are what she told you:
- notice: the feature every look should lead with.
- soften: what to even out in every look.
- vibe: how far to push each look within its step.
- lip: the direction of the lip color in every look, deepening with each step.
- never: things she will not wear. Never use them.
- skin_type: the base finish. Dry skin gets dewy; oily skin gets soft-matte with set powder; combination gets matte in the T-zone and glow on the cheeks.
- budget: prefer products in her price range.

Each look's steps are exactly what will be applied to her photo, in plain words she can follow, naming the products.
Always answer by calling the write_report tool exactly once, with no other text."""

REPORT_TOOL = {
    "name": "write_report",
    "description": "Write the client's face report and three recommended looks.",
    "input_schema": {
        "type": "object",
        "required": ["summary", "findings", "looks"],
        "properties": {
            "summary": {"type": "string", "description": "One sentence about what suits her most."},
            "findings": {
                "type": "array",
                "minItems": 6,
                "maxItems": 6,
                "items": {
                    "type": "object",
                    "required": ["key", "label", "value", "note"],
                    "properties": {
                        "key": {"type": "string", "enum": ["undertone", "skin_tone", "face_shape", "eyes", "lips", "features"]},
                        "label": {"type": "string", "description": "Short label, e.g. Undertone."},
                        "value": {"type": "string", "description": "The finding in a few words, e.g. Cool, with olive."},
                        "note": {"type": "string", "description": "One sentence on how makeup can enhance this, never a flaw."},
                    },
                },
            },
            "looks": {
                "type": "array",
                "minItems": 3,
                "maxItems": 3,
                "items": {
                    "type": "object",
                    "required": ["occasion", "name", "description", "steps", "colors", "product_ids"],
                    "properties": {
                        "occasion": {"type": "string", "enum": ["soft_glam", "night_out", "full_glam"]},
                        "name": {"type": "string", "description": "Two to four words, e.g. Bare, warmed."},
                        "description": {"type": "string", "description": "One sentence."},
                        "steps": {"type": "array", "minItems": 3, "maxItems": 4, "items": {"type": "string"}},
                        "colors": {
                            "type": "object",
                            "required": ["lips", "cheeks", "eyes"],
                            "properties": {
                                "lips": {"type": "string", "pattern": "^#[0-9A-Fa-f]{6}$"},
                                "cheeks": {"type": "string", "pattern": "^#[0-9A-Fa-f]{6}$"},
                                "eyes": {"type": "string", "pattern": "^#[0-9A-Fa-f]{6}$"},
                            },
                        },
                        "product_ids": {"type": "array", "minItems": 1, "maxItems": 3, "items": {"type": "string"}, "description": "One lips, one cheeks and one eyes product where the catalog has one that suits her."},
                    },
                },
            },
        },
    },
}


def build_user_text(quiz: dict, catalog: list[dict]) -> str:
    return (
        "The photos above are her front, left and right selfies.\n\n"
        f"Her quiz answers:\n{json.dumps(quiz, indent=2)}\n\n"
        f"Product catalog:\n{json.dumps(catalog, indent=2)}\n\n"
        "Write her report with the write_report tool: one finding for each key, "
        "and one soft_glam, one night_out and one full_glam look, in that order."
    )
