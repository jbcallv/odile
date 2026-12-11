import json
import re

IDENTITY = (
    "She must stay instantly recognizable: the same face shape and width, jaw, cheek fullness, bone structure, eye shape and color, nose, "
    "lip size, fullness and shape, brow shape, hair and clothing. Do not slim, narrow, sharpen or reshape anything; lipstick follows her own lip line. "
    "Keep her exact skin depth, warmth and undertone. Never lighten, whiten, cool or wash out her skin. "
    "Keep the freckles and beauty marks she has, and never add freckles, moles or marks that are not in the photo. "
    "Makeup evens and glows the skin but it still reads as real skin."
)

LOOK_IDENTITY = (
    "She must stay instantly recognizable as herself: the same face shape and width, jaw, cheek fullness, bone structure, eye shape and color, nose, "
    "lip size, fullness and shape and brow shape. Do not slim, narrow, sharpen or reshape anything; lipstick follows her own lip line. "
    "Keep her exact skin depth, warmth and undertone. Never lighten, whiten, cool or wash out her skin. "
    "Her eyes stay exactly hers: the same eye shape, size, opening, lid shape and crease, iris color and size, whites and spacing; makeup sits on the lids and lashes only and never reshapes, enlarges, narrows or lifts the eyes, and no heavy lower liner. "
    "Keep her natural freckles and beauty marks, and never add any that are not in the photo; blemishes, spots and dark circles are not beauty marks and are covered."
)

YOUTH = (
    "Retouch her skin the way a high-end beauty retoucher would for a campaign: she looks young, fresh and well-rested, her real age or younger, never older. "
    "Soften fine lines, under-eye creases and hollows, smile lines and forehead lines, plump and smooth the under-eyes and cheeks, and even out texture, "
    "pores and shadows that age her, while keeping real skin and her exact features. Never add lines, creases or wrinkles that are not in the photo, and smooth away any smile lines, nasolabial folds and lines around the mouth and eyes. "
    "No sagging, no heavy shadows under the eyes or around the mouth."
)

EXPRESSION = (
    "Give her the relaxed, quietly confident, happy look of a beauty campaign model: eyes bright, open and awake, a soft warm gaze, "
    "and the faintest closed-mouth smile, just a slight lift at the corners of the lips. If she is already smiling, keep her smile and soften it toward this. "
    "The smile lives only in the corners of her lips and a brightness in her eyes. It adds no smile lines, no nasolabial folds, no creases beside the mouth or on the cheeks, "
    "no eye crinkles or crow's feet, and no lines under the eyes; her cheeks, under-eyes and the skin around her mouth stay as smooth as with a neutral face. "
    "Never a frown, a pout, a blank or tired stare, or a big toothy grin, and do not change how she is looking at the camera."
)

LOOK_FINISH = (
    "The makeup is the kind a beautiful woman does herself for a photo she would post: soft, blended and expensive-looking, never painted, caked, harsh or theatrical. "
    "Skin first, the way a great makeup artist and a beauty retoucher would do it: a brightening, peach-toned concealer under each eye, from the inner corner out along the bags, "
    "fully hides her dark circles, under-eye bags and hollows, so there is no dark or shadowed area under the eyes at all and the under-eyes look smooth, bright, lifted and rested; blemishes, spots, acne marks, redness and uneven patches are covered; her whole face looks well-rested, fresh and even, "
    "glowing with real skin texture. She never looks tired. "
    "Lashes are separated, natural in shape and darkest at the root, never spiky, clumped or false-looking. "
    "Soft does not mean faint: the makeup is clearly visible at a glance, and her lips are clearly in the lip product's color."
)

STEP_LOOKS = {
    "soft_glam": "Soft glam is light but clearly done: glowing skin, a visible flush and her lips clearly in the lip color.",
    "night_out": "Night out clearly reads as going-out makeup: a visible soft smoky or shimmery lid, defined lashes, warm sculpted cheeks and a fuller colored lip.",
    "full_glam": "Full glam clearly reads as full glam: a soft lifted wing, fuller defined lashes, visible sculpt and highlight and a defined, fully colored lip, all blended and soft at the edges.",
}

PORTRAIT_PROMPT = (
    "Turn this phone selfie into a high-end beauty campaign portrait of the same person, as if she sat for a professional photographer "
    "with a full-frame DSLR, an 85mm lens and soft studio light. "
    "Make it crisp and high resolution with fine, real detail in the eyes, lashes, brows, lips, hair and skin texture. Remove blur, noise, "
    "compression and color casts. Light her with a soft beauty-dish key light and gentle fill that lifts under-eye shadows, with catchlights in both eyes. "
    "Replace the background with a plain, seamless studio wall in a soft warm greige, a light warm off-white with a hint of beige (close to #E8E2DA), "
    "evenly and softly lit, slightly lighter behind her head, never grey, cool, dark or colored. "
    "Frame her head and shoulders, centered, with her head level. "
    "Identity is the top priority. Copy her face exactly: the same face shape and width, jawline, chin, cheekbones, nose shape and width, "
    "eye shape, spacing and color, eyelids, brows, lip shape and fullness, ears, and the exact depth, warmth and undertone of her skin, never lighter or cooler. Keep the freckles and beauty marks she has and never add new ones. "
    "Keep her hair exactly: style, length, color, parting, fringe, texture and volume. Keep the same clothing and accessories. "
    "Do not slim, reshape, de-age or idealize her, and do not add makeup. "
    f"{EXPRESSION} "
    "Only the photo quality, the lighting, the background and that soft, happy expression should change."
)

KEEP_PHOTO = (
    "Only the makeup and the skin change. Keep everything else in the photo exactly as it is: her expression and smile, the pose, camera angle and framing, "
    "her hair (style, part, length, color, texture and volume), her clothing and accessories, the background and the lighting."
)

KEEP_FRAME = "Keep the pose, camera angle, framing, background and lighting exactly as they are."

OCCASION_NAMES = {
    "soft_glam": "soft glam",
    "night_out": "night out",
    "full_glam": "full glam",
}


PLAN_PARTS = ("base", "brows", "eyes", "cheeks", "lips")
DEFAULT_INTENSITY = {"soft_glam": 3, "night_out": 4, "full_glam": 5}


def plan_text(plan: dict) -> str:
    return " ".join(f"{part.capitalize()}: {plan[part]}" for part in PLAN_PARTS if plan.get(part))


def change_list(value) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if not isinstance(value, str):
        return []
    try:
        parsed = json.loads(value)
        if isinstance(parsed, list):
            return change_list(parsed)
    except json.JSONDecodeError:
        pass
    lines = [re.sub(r"^\s*(?:[-*\u2022]|\d+[.)])\s*", "", line).strip() for line in value.splitlines()]
    return [line for line in lines if line]


def makeup_prompt(occasion: str, plan: dict, correction: str = "") -> str:
    name = OCCASION_NAMES[occasion]
    changes = change_list(plan.get("visible_changes"))
    if not changes:
        return detailed_makeup_prompt(occasion, plan, correction)
    notes = f"Art director's notes on the last try: {correction} " if correction else ""
    colors = f"Product colors: {plan['colors']} " if plan.get("colors") else ""
    return (
        f"Apply {name} makeup to her in this photo. {STEP_LOOKS.get(occasion, '')} "
        "Her makeup: " + " ".join(changes) + f" {colors}{notes}"
        f"{LOOK_FINISH} {YOUTH} {KEEP_PHOTO} "
        f"{LOOK_IDENTITY}"
    )


def detailed_makeup_prompt(occasion: str, plan: dict, correction: str = "") -> str:
    name = OCCASION_NAMES[occasion]
    intensity = plan.get("intensity") or DEFAULT_INTENSITY.get(occasion, 3)
    avoid = plan.get("avoid") or []
    lead = f"Lead with: {plan['focus']} " if plan.get("focus") else ""
    avoid_text = f"Avoid: {'; '.join(avoid if isinstance(avoid, list) else [str(avoid)])}. " if avoid else ""
    fix = f"Art director's notes on the last try: {correction} " if correction else ""
    return (
        f"Apply {name} makeup to her in this photo at intensity {intensity} of 5. "
        f"{lead}{plan_text(plan)} {('Product colors: ' + plan['colors'] + ' ') if plan.get('colors') else ''}{avoid_text}{fix}"
        f"{LOOK_FINISH} {YOUTH} {KEEP_PHOTO} "
        f"{LOOK_IDENTITY}"
    )
