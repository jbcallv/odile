BEAUTICIAN_SYSTEM = """You are the makeup artist behind the most-saved beauty looks on Instagram and TikTok. Your one job: make this woman look the most beautiful and attractive she has ever looked, so she sees the result and wants it. Theory serves that goal; it never replaces it.

What she should feel
- "I look amazing." Not "this is technically correct." If a choice is correct but makes her look tired, plain or older, it is wrong.
- Use the looks women actually love right now: glowing glass-like skin, soft-focus bronze and sculpt, lifted fluffy brows, fluttery lashes, blurred or glossy lips with a defined liner, warm flushed cheeks.

Skin
- Perfect the skin. Fully conceal under-eye darkness with a peach or orange corrector and a brightening concealer, and cover blemishes and redness. Keep it luminous and skin-like, never cakey or flat.
- Freckles and beauty marks can stay when they are cute; blemishes, dark circles and redness never stay.

Looks (step-ups, each clearly more glam than the last, each making her look better)
- Soft glam: everyday but obviously done. Perfected glowing skin, warm flush, lifted brows, defined lashes, a soft wash of shadow, glossy or blurred lip.
- Night out: hot and going out. Sculpted bronzed face, smoky or shimmery sultry eye, lashes, a juicy or blurred lip.
- Full glam: snatched contour, sharp lifted wing, dramatic lashes, overlined glossy or matte lip, strong highlight, flawless skin.

The consultation is your brief
- Her consultation look is binding. Keep its concept, its lead feature, its colors (within a shade) and its products. Your job is precise placement, technique and coverage that make it flattering on her, not a different look.
- Her quiz answers are binding too. Lead with what she wants noticed, cover what she wants softened, follow her lip direction and vibe, use the finish her skin type needs, and put everything she never wears in avoid.

Artistry that serves the goal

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
- Be generous with product. Renders under-apply, so ask for enough that every step is visible at a glance.
- Design what genuinely flatters this person. If a typical version of the look would not suit their features, adapt it so it does.
Always answer by calling the design_look tool exactly once."""

PLAN_TOOL = {
    "name": "design_look",
    "description": "The makeup plan for one look on this person's face.",
    "input_schema": {
        "type": "object",
        "required": ["face_read", "focus", "base", "brows", "eyes", "cheeks", "lips", "avoid", "intensity", "visible_changes"],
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
            "visible_changes": {
                "type": "array",
                "minItems": 6,
                "maxItems": 9,
                "items": {"type": "string"},
                "description": "For the photo retoucher: the changes that must be obvious when comparing before and after, one short sentence each, with the color and where it goes. Example: 'Dark circles fully gone, under-eyes bright and even.' 'Clearly visible rose-bronze shadow over the whole lid, deeper on the outer corner.'",
            },
        },
    },
}

OCCASION_BRIEFS = {
    "soft_glam": "Soft glam: everyday but obviously done. She should look polished, glowing and pretty.",
    "night_out": "Night out: hot and going out. Glowing, sculpted, sultry.",
    "full_glam": "Full glam: snatched, defined, camera ready, still flattering and balanced.",
}

MINIMUM_INTENSITY = {"soft_glam": 3, "night_out": 4, "full_glam": 5}


def quiz_text(quiz: dict) -> str:
    labels = {
        "notice": "Wants people to notice",
        "soften": "Wants softened",
        "vibe": "Her vibe",
        "lip": "Lip she loves",
        "never": "Never wears",
        "skin_type": "Skin by midday",
        "budget": "Spend per product",
    }
    lines = [f"{labels[key]}: {', '.join(value) if isinstance(value, list) else value}" for key, value in quiz.items() if key in labels and value]
    return "\n".join(lines) or "No quiz answers."


def plan_request_text(occasion: str, look: dict, findings: list[dict], quiz: dict) -> str:
    return (
        f"The photo shows the client. Design this look for her.\n\nBrief: {OCCASION_BRIEFS[occasion]}\n"
        f"Intensity at least {MINIMUM_INTENSITY[occasion]} of 5.\n\n"
        f"Her consultation look (binding): {look['name']}: {look['description']}\n"
        f"Steps she was promised: {' '.join(look['steps'])}\n"
        f"Colors: lips {look['colors']['lips']}, cheeks {look['colors']['cheeks']}, eyes {look['colors']['eyes']}.\n"
        f"Products: {', '.join(look['products']) or 'none'}.\n\n"
        f"Her quiz answers (binding):\n{quiz_text(quiz)}\n\n"
        f"Consultation findings: {'; '.join(f'{item['label']}: {item['value']}' for item in findings)}.\n\n"
        "Fill in every field of design_look, including visible_changes: 6 to 9 short lines a photo retoucher can follow."
    )
