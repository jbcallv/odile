import json
import re

IDENTITY = (
    "She must stay instantly recognizable: the same face shape and width, jaw, cheek fullness, bone structure, eye shape and color, nose, "
    "lip size, fullness and shape, brow shape, hair and clothing. Do not slim, narrow, sharpen or reshape anything; lipstick follows her own lip line. "
    "Keep her exact skin depth, warmth and undertone. Never lighten, whiten, cool or wash out her skin. "
    "Keep the freckles and beauty marks she has, and never add freckles, moles or marks that are not in the photo. "
    "Makeup evens and glows the skin but it still reads as real skin."
)

EXPRESSION = (
    "Keep her own expression. If she is smiling, keep the same smile, including how her eyes smile. "
    "Only if her face looks tense or tired, relax it very slightly: soften a furrowed brow and let her eyes look awake. "
    "Never add a smile that is not there, and do not change how she is looking at the camera."
)

LOOK_MOODS = {
    "soft_glam": "She can look a touch more relaxed and pleased with herself.",
    "night_out": "She can look a touch more confident, with a slightly softer, sultrier gaze.",
    "full_glam": "She can look a touch more confident and self-assured.",
}

PORTRAIT_PROMPT = (
    "Turn this phone selfie into a high-end beauty campaign portrait of the same person, as if she sat for a professional photographer "
    "with a full-frame DSLR, an 85mm lens and soft studio light. "
    "Make it crisp and high resolution with fine, real detail in the eyes, lashes, brows, lips, hair and skin texture. Remove blur, noise, "
    "compression and color casts. Light her with a soft beauty-dish key light and gentle fill that lifts under-eye shadows, with catchlights in both eyes. "
    "Replace the background with a plain, seamless studio wall in one solid color, softly lit, chosen to flatter her skin tone, hair and outfit "
    "from: warm ivory, soft blush pink, warm sand, warm taupe, deep espresso brown or soft charcoal grey. "
    "Frame her head and shoulders, centered, with her head level. "
    "Identity is the top priority. Copy her face exactly: the same face shape and width, jawline, chin, cheekbones, nose shape and width, "
    "eye shape, spacing and color, eyelids, brows, lip shape and fullness, ears, and the exact depth, warmth and undertone of her skin, never lighter or cooler. Keep the freckles and beauty marks she has and never add new ones. "
    "Keep her hair exactly: style, length, color, parting, fringe, texture and volume. Keep the same clothing and accessories. "
    "Do not slim, reshape, de-age or idealize her, and do not add makeup. "
    f"{EXPRESSION} "
    "Only the photo quality, the lighting and the background should change."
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
    fix = f"Last time this was too faint, so push it further: {correction} " if correction else ""
    colors = f"Use these exact product colors: {plan['colors']} " if plan.get("colors") else ""
    return (
        f"Retouch this photo to show her wearing professionally applied {name} makeup. "
        "Every change below must be obvious when the before and after are side by side: "
        + " ".join(f"{index}. {change}" for index, change in enumerate(changes, start=1))
        + f" {colors}{fix}"
        "Skin looks even and luminous. "
        f"Keep her own expression and mouth shape; {LOOK_MOODS.get(occasion, '').lower()} "
        "Keep the pose, framing, background and lighting. "
        f"{IDENTITY}"
    )


def detailed_makeup_prompt(occasion: str, plan: dict, correction: str = "") -> str:
    name = OCCASION_NAMES[occasion]
    intensity = plan.get("intensity") or DEFAULT_INTENSITY.get(occasion, 3)
    avoid = plan.get("avoid") or []
    lead = f"Lead with: {plan['focus']} " if plan.get("focus") else ""
    avoid_text = f"Avoid: {'; '.join(avoid if isinstance(avoid, list) else [str(avoid)])}. " if avoid else ""
    fix = f"Corrections from the art director: {correction} " if correction else ""
    return (
        f"Apply this {name} makeup, designed for her by a senior makeup artist, at intensity {intensity} of 5. "
        f"{lead}{plan_text(plan)} {('Use these exact product colors: ' + plan['colors'] + ' ') if plan.get('colors') else ''}{avoid_text}{fix}"
        "This is the after photo of a makeover: she must look clearly more beautiful, polished and desirable than before, "
        "like the cover of a beauty campaign she would proudly post. "
        "Apply the makeup fully and visibly; under-applied makeup is the most common failure. "
        "The base evens and brightens the skin so it looks luminous and even. "
        "Eyes look bright and awake with full, defined lashes. Blush, bronzer and highlight are clearly visible and blended. "
        "Lips are crisp, even and fully colored. "
        f"Keep her own expression and mouth shape, and keep a smile if she is smiling; {LOOK_MOODS.get(occasion, '').lower()} "
        "Keep the pose, camera angle, framing, background and lighting as they are. "
        f"{IDENTITY}"
    )
