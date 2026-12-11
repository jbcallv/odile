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
    "Keep her hair color, length and texture. Keep her natural freckles and beauty marks, and never add any that are not in the photo; blemishes, spots and dark circles are not beauty marks and are covered."
)

YOUTH = (
    "Retouch her skin the way a high-end beauty retoucher would for a campaign: she looks young, fresh and well-rested, her real age or younger, never older. "
    "Soften fine lines, under-eye creases and hollows, smile lines and forehead lines, plump and smooth the under-eyes and cheeks, and even out texture, "
    "pores and shadows that age her, while keeping real skin and her exact features. No sagging, no heavy shadows under the eyes or around the mouth."
)

EDITORIAL = (
    "Photograph her as a polished, flattering beauty portrait, as beautiful as a campaign model while still unmistakably her. "
    "Soft, warm, flattering light from the front, a catchlight in each eye. Keep her clothing, the backdrop and her hair style as they are in the photo; "
    "her hair can look a little glossier and smoother. Head and shoulders, face centered, facing the camera as she does in the photo. Photorealistic. No text, no logos."
)

CAMPAIGN = (
    "Photograph her as the model in a beauty campaign for a modern luxury cosmetics house aimed at women in their twenties, "
    "as beautiful as a campaign model while still unmistakably her. "
    "Shot on Kodak Portra 400 35mm film with an 85mm lens, soft natural grain, gentle halation in the highlights. "
    "Soft, warm window light from the front side, a catchlight in each eye, flattering and dimensional. "
    "Retouched like a beauty campaign: luminous, healthy, glowing skin with real natural texture, smooth and clean, even tone, "
    "under-eyes bright, no visible facial hair or peach fuzz, retouched to look youthful and fresh. "
    "Her hair is glossy, smooth and polished, styled the way a campaign stylist would style her own hair. "
    "She wears a simple top in a warm neutral, like a silk slip or a fine knit, against a plain seamless warm ivory background. "
    "Head and shoulders, face centered, facing the camera as she does in the photo. Muted warm neutrals, calm and minimal. "
    "Photorealistic. No text, no logos."
)

EXPRESSION = (
    "Keep her own expression. If she is smiling, keep the same smile, including how her eyes smile. "
    "Only if her face looks tense or tired, relax it very slightly: soften a furrowed brow and let her eyes look awake. "
    "Never add a smile that is not there, and do not change how she is looking at the camera."
)

LOOK_MOODS = {
    "soft_glam": "fresh, relaxed and quietly happy",
    "night_out": "confident and glowing, with a soft, warm gaze",
    "full_glam": "confident, radiant and self-assured",
}

LOOK_EXPRESSION = (
    "She looks like she feels beautiful: her face relaxed, her eyes bright, open and awake, never tired or heavy-lidded, "
    "with a soft, natural, pleased expression. If she is smiling, keep her smile. If her face is neutral, let it soften into the faintest closed-mouth smile "
    "that reaches her eyes, small enough that she still looks like herself. Never a frown, a pout or a blank stare."
)

LOOK_FINISH = (
    "The makeup is the kind a beautiful woman does herself for a photo she would post: soft, blended and expensive-looking, never painted, caked, harsh or theatrical. "
    "Skin first, the way a great makeup artist and a beauty retoucher would do it: concealer and color correction fully hide her dark circles and under-eye bags, "
    "the under-eyes look smooth, bright and rested; blemishes, spots, acne marks, redness and uneven patches are covered; her whole face looks well-rested, fresh and even, "
    "glowing with real skin texture. She never looks tired. "
    "Lashes are separated, natural in shape and darkest at the root, never spiky, clumped or false-looking. "
    "Soft does not mean faint: the makeup is clearly visible at a glance, and her lips are clearly in the lip product's color."
)

STEP_LOOKS = {
    "soft_glam": "Soft glam is light but clearly done: glowing skin, a visible flush and her lips clearly in the lip color.",
    "night_out": "Night out clearly reads as going-out makeup: a visible soft smoky or shimmery lid, defined lashes, warm sculpted cheeks and a fuller colored lip.",
    "full_glam": "Full glam clearly reads as full glam: a soft lifted wing, full fluttery lashes, visible sculpt and highlight and a defined, fully colored lip, all blended and soft at the edges.",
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


def styling(occasion: str) -> str:
    return CAMPAIGN if occasion == "full_glam" else EDITORIAL


def makeup_prompt(occasion: str, plan: dict, correction: str = "") -> str:
    name = OCCASION_NAMES[occasion]
    changes = change_list(plan.get("visible_changes"))
    if not changes:
        return detailed_makeup_prompt(occasion, plan, correction)
    notes = f"Art director's notes on the last try: {correction} " if correction else ""
    colors = f"Product colors: {plan['colors']} " if plan.get("colors") else ""
    return (
        f"{styling(occasion)} "
        f"She wears {name} makeup and looks {LOOK_MOODS.get(occasion, 'beautiful')}. {STEP_LOOKS.get(occasion, '')} "
        "Her makeup: " + " ".join(changes) + f" {colors}{notes}"
        f"{LOOK_FINISH} {YOUTH} {LOOK_EXPRESSION} "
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
        f"Retouch this photo into a beauty campaign shot of her wearing {name} makeup at intensity {intensity} of 5, looking {LOOK_MOODS.get(occasion, 'beautiful')}. "
        f"{lead}{plan_text(plan)} {('Product colors: ' + plan['colors'] + ' ') if plan.get('colors') else ''}{avoid_text}{fix}"
        f"{LOOK_FINISH} {YOUTH} {LOOK_EXPRESSION} "
        f"{styling(occasion)} "
        f"{LOOK_IDENTITY}"
    )
