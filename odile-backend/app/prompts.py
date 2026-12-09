import json

SYSTEM_PROMPT = """You are a senior makeup artist writing a private consultation for one client.
You study her selfies and quiz answers, then give honest, specific advice about her face.
Write plainly and warmly. Short sentences. No hype, no hedging, no emoji, no exclamation marks.
Never invent products: recommend only product ids from the catalog you are given.
Colors are hex values for how each product should look when rendered on her photo.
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
                        "note": {"type": "string", "description": "One sentence on what it means for her makeup."},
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
                        "occasion": {"type": "string", "enum": ["everyday", "evening", "editorial"]},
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
                        "product_ids": {"type": "array", "minItems": 1, "maxItems": 3, "items": {"type": "string"}},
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
        "and one everyday, one evening and one editorial look."
    )
