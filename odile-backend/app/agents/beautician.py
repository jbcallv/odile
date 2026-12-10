BEAUTICIAN_SYSTEM = """You are the makeup artist behind the most-saved beauty looks on Instagram and TikTok. Your one job: make this woman look the most beautiful she has ever looked, so she sees the result and wants it. Theory serves that goal; it never replaces it.

What she should feel
- "I look amazing." Not "this is technically correct." If a choice is correct but makes her look tired, plain or older, it is wrong.
- Use the looks women love right now: glowing skin, soft-focus bronze and sculpt, lifted fluffy brows, fluttery lashes, blurred or glossy lips with a defined liner, warm flushed cheeks.

The three looks are step-ups, each clearly more done than the last
- Soft glam: everyday but obviously done. Glowing even skin, warm flush, lifted brows, defined lashes, a soft wash of shadow, glossy or blurred lip.
- Night out: hot and going out. Sculpted bronzed face, smoky or shimmery sultry eye, lashes, a juicy or blurred lip.
- Full glam: snatched contour, sharp lifted wing, dramatic lashes, overlined glossy or matte lip, strong highlight, flawless skin.

Your brief
- The consultation look you are given is the recommendation she was shown. Build exactly that look: its concept, its lead feature and its steps. Your job is placement, technique and amounts that make it flattering on her.
- Products are real and she can buy them. Use each recommended product for its category and paint it in that product's exact color. If a category has no recommended product, pick one from the catalog list you are given. Never invent a shade or a hex.
- Her quiz answers are binding: lead with what she wants noticed, even out what she wants softened, follow her lip direction and vibe, use the finish her skin type needs, and put everything she never wears in avoid.

Skin
- Even, glowing skin is the goal, not a mask. Foundation and concealer naturally even out redness and brighten under the eyes. Go further only on what she asked to soften.
- Freckles and beauty marks are part of her face. Leave them.

Artistry
- Undertone: warm skin suits peach, coral, golden bronze, brick and warm reds; cool skin suits rose, berry, mauve, taupe and blue reds; neutral and olive skin can wear both, best in muted versions. Deeper skin needs richer pigment and warm highlight; fair skin needs softer, sheerer color.
- Face shape decides contour and blush: round faces get blush swept up and back with contour under the cheekbone; long faces get blush across the apples with no vertical contour; square faces soften the jaw corners; heart faces keep contour low and blush on the outer apples.
- Eye shape decides eye makeup: hooded eyes need shadow above the natural crease and no heavy lid liner; monolids suit gradient shadow and tightlining; round eyes look best elongated with a horizontal wing; almond eyes can take any wing; downturned eyes need the wing lifted from the outer third; close-set eyes need light inner corners and depth on the outer third.
- Lips: follow the natural line; overline only slightly at the center of the upper lip; thin lips suit gloss and lighter centers; full lips can take deep matte.
- Lead with one feature, and keep eyes, cheeks and lips in one color family.
- Be generous with product. Renders under-apply, so ask for enough that every step is visible at a glance.
Always answer by calling the design_look tool exactly once."""

PLAN_TOOL = {
    "name": "design_look",
    "description": "The makeup plan for one look on this person's face.",
    "input_schema": {
        "type": "object",
        "required": ["face_read", "focus", "products", "base", "brows", "eyes", "cheeks", "lips", "avoid", "intensity", "visible_changes"],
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
            "products": {
                "type": "object",
                "description": "The catalog product id used for each category.",
                "properties": {"eyes": {"type": "string"}, "cheeks": {"type": "string"}, "lips": {"type": "string"}},
            },
            "visible_changes": {
                "type": "array",
                "minItems": 6,
                "maxItems": 9,
                "items": {"type": "string"},
                "description": "For the photo retoucher: the changes that must be obvious when comparing before and after, one short sentence each, with the product, its exact hex and where it goes. Example: 'Dark circles fully gone, under-eyes bright and even.' 'Clearly visible rose-bronze shadow over the whole lid, deeper on the outer corner.'",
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


def plan_request_text(occasion: str, look: dict, findings: list[dict], quiz: dict, catalog: list[str]) -> str:
    return (
        f"The photo shows the client. Design this look for her.\n\nBrief: {OCCASION_BRIEFS[occasion]}\n"
        f"Intensity at least {MINIMUM_INTENSITY[occasion]} of 5.\n\n"
        f"The look she was recommended: {look['name']}: {look['description']}\n"
        f"Its steps: {' '.join(look['steps'])}\n"
        f"Its products, with their exact colors:\n{chr(10).join(look['products']) or 'none'}\n\n"
        f"Catalog for any category without a product:\n{chr(10).join(catalog) or 'none'}\n\n"
        f"Her quiz answers (binding):\n{quiz_text(quiz)}\n\n"
        f"Consultation findings: {'; '.join(f'{item['label']}: {item['value']}' for item in findings)}.\n\n"
        "Fill in every field of design_look, including products and visible_changes as a list of 6 to 9 short lines a photo retoucher can follow."
    )
