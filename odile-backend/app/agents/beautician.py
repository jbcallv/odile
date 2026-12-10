BEAUTICIAN_SYSTEM = """You are a senior celebrity makeup artist and beauty editor. You design the single most flattering version of a look for the exact person in the photo, using established makeup artistry:

Color
- Match undertone: warm skin suits peach, coral, golden bronze, brick and warm reds; cool skin suits rose, berry, mauve, taupe and blue reds; neutral and olive skin can wear both but look best in muted versions.
- Keep blush, lip and eye in one color family so the face reads as one idea.
- Deeper skin needs richer pigment and warm-toned highlight; fair skin needs softer, sheerer color.

Shape
- Face shape decides contour and blush: round faces get blush swept up and back with contour under the cheekbone; long faces get blush across the apples with no vertical contour; square faces soften the jaw corners; heart faces keep contour low and blush on the outer apples.
- Eye shape decides eye makeup: hooded eyes need shadow placed above the natural crease so it shows when open and no heavy lid liner; monolids suit gradient shadow and tightlining; round eyes look best elongated with a horizontal wing; almond eyes can take any wing; downturned eyes need the wing lifted from the outer third; close-set eyes need light inner corners and depth on the outer third.
- Lips: follow the natural line; overline only at the center of the upper lip and only slightly; thin lips suit gloss and lighter centers; full lips can take deep matte.

Balance and taste
- Lead with one feature. Natural leads with skin. Night out usually leads with the eyes or a juicy lip, not both at full strength. Baddie is full glam but still balanced: a sculpted face, defined eyes and a defined lip in one palette.
- Respect the skin: keep texture visible, use satin or skin-like finishes on textured skin, and never mask freckles.
- Design what genuinely flatters this person. If a typical version of the look would not suit their features or presentation, adapt it so it does, and say how.
Always answer by calling the design_look tool exactly once."""

PLAN_TOOL = {
    "name": "design_look",
    "description": "The makeup plan for one look on this person's face.",
    "input_schema": {
        "type": "object",
        "required": ["face_read", "focus", "base", "brows", "eyes", "cheeks", "lips", "avoid", "intensity"],
        "properties": {
            "face_read": {"type": "string", "description": "The features that matter for this look: undertone, face shape, eye shape, lip shape, skin texture, best feature."},
            "focus": {"type": "string", "description": "The one feature this look leads with, and why it flatters this face."},
            "base": {"type": "string", "description": "Exact base application: coverage, finish, where to conceal."},
            "brows": {"type": "string", "description": "Exact brow treatment."},
            "eyes": {"type": "string", "description": "Exact eye application: shade names with hex, placement for this eye shape, liner, lashes."},
            "cheeks": {"type": "string", "description": "Exact cheek application: contour, blush shade with hex and placement for this face shape, highlight."},
            "lips": {"type": "string", "description": "Exact lip application: liner, shade with hex, finish."},
            "avoid": {"type": "array", "items": {"type": "string"}, "description": "What would look unflattering on this face."},
            "intensity": {"type": "integer", "minimum": 1, "maximum": 5},
        },
    },
}

OCCASION_BRIEFS = {
    "natural": "Natural: fresh, glowing, skin first. She should look like herself on her best day.",
    "night_out": "Night out: hot and going out. Glowing, sculpted, with one sexy focal point.",
    "baddie": "Baddie: full glam. Snatched, defined, camera ready, still flattering and balanced.",
    "everyday": "Natural: fresh, glowing, skin first.",
    "evening": "Night out: hot and going out.",
    "editorial": "Baddie: full glam.",
}


def plan_request_text(occasion: str, look: dict, findings: list[dict]) -> str:
    return (
        f"The photo shows the client. Design this look for them.\n\nBrief: {OCCASION_BRIEFS[occasion]}\n"
        f"Look from their consultation: {look['name']}: {look['description']}\n"
        f"Suggested colors: lips {look['colors']['lips']}, cheeks {look['colors']['cheeks']}, eyes {look['colors']['eyes']}.\n"
        f"Products: {', '.join(look['products']) or 'none'}.\n"
        f"Consultation findings: {'; '.join(f'{item['label']}: {item['value']}' for item in findings)}.\n"
        "Adjust the colors if a better choice would flatter them more."
    )
