IDENTITY = (
    "Keep her exact identity so anyone who knows her recognizes her instantly: the same bone structure, face shape, "
    "eye shape and color, nose, lip shape, brow shape, ears, skin tone, beauty marks, hairline, hair and clothing. "
    "Do not slim or reshape her face or features. Makeup may perfect her skin, but it must still read as real skin."
)

EXPRESSION = (
    "Give her a relaxed, confident, attractive expression even if the selfie looks tired, tense or flat: soft relaxed brows, "
    "bright engaged eyes looking into the lens with clear catchlights, relaxed jaw, and lips gently closed with the faint hint of a smile. "
    "Keep the same mouth and teeth shape; only the mood changes. She should look like she feels good about herself."
)

LOOK_MOODS = {
    "natural": "Expression: warm and fresh, a soft hint of a smile, glowing and approachable.",
    "night_out": "Expression: confident and sultry, a soft knowing gaze, lips relaxed and slightly parted or a faint smile.",
    "baddie": "Expression: fierce and confident, chin a touch down, intense gaze into the lens, a soft pout.",
}

PORTRAIT_PROMPT = (
    "Turn this phone selfie into a high-end beauty campaign portrait, as if the same person sat for a professional photographer "
    "with a full-frame DSLR, an 85mm lens and soft studio lighting. "
    "Make it crisp and high resolution with fine, real detail in the eyes, lashes, brows, lips, hair and skin texture. Remove blur, noise, "
    "compression and color casts. Light the face with soft, flattering, even studio light. "
    "Replace the background with a plain, seamless studio wall in one solid color, softly lit, chosen to flatter her skin tone, hair and outfit "
    "from: warm ivory, soft blush pink, warm sand, warm taupe, deep espresso brown or soft charcoal grey. "
    "Frame her head and shoulders, centered, with her head level. "
    "IDENTITY IS THE TOP PRIORITY. She must be instantly recognizable as exactly the same person. Copy her face exactly from the photo: "
    "the same face shape and width, jawline, chin, cheekbones, nose shape and width, eye shape, eye spacing and eye color, eyelids, brows, "
    "lip shape and fullness, ears, skin tone and undertone, every mole, freckle and mark in the same place, and any facial hair exactly as it is. "
    "Keep her hair exactly: the same style, length, color, parting, fringe, texture and volume. Keep the same clothing and accessories. "
    "Do not slim, reshape, de-age or idealize her features, and do not add makeup. "
    "Flattering light is expected: a soft beauty-dish key light with gentle fill that lifts under-eye shadows, catchlights in both eyes, "
    "and skin that looks healthy and even while keeping real texture. "
    f"{EXPRESSION} "
    "Only the photo quality, the lighting, the background and her mood should change."
)

KEEP_FRAME = "Keep the pose, camera angle, framing, background and lighting exactly as they are."

OCCASION_NAMES = {
    "natural": "natural",
    "night_out": "night out",
    "baddie": "full baddie glam",
    "everyday": "natural",
    "evening": "night out",
    "editorial": "full baddie glam",
}


PLAN_PARTS = ("base", "brows", "eyes", "cheeks", "lips")
DEFAULT_INTENSITY = {"natural": 3, "night_out": 4, "baddie": 5}


def plan_text(plan: dict) -> str:
    return " ".join(f"{part.capitalize()}: {plan[part]}" for part in PLAN_PARTS if plan.get(part))


def makeup_prompt(occasion: str, plan: dict, correction: str = "") -> str:
    name = OCCASION_NAMES[occasion]
    intensity = plan.get("intensity") or DEFAULT_INTENSITY.get(occasion, 3)
    avoid = plan.get("avoid") or []
    lead = f"Lead with: {plan['focus']} " if plan.get("focus") else ""
    avoid_text = f"Avoid: {'; '.join(avoid if isinstance(avoid, list) else [str(avoid)])}. " if avoid else ""
    fix = f"Corrections from the art director: {correction} " if correction else ""
    return (
        f"Apply this {name} makeup, designed for her by a senior makeup artist, at intensity {intensity} of 5. "
        f"{lead}{plan_text(plan)} {avoid_text}{fix}"
        "This is the after photo of a makeover: she must look clearly more beautiful, polished and desirable than before, "
        "like the cover of a beauty campaign she would proudly post. "
        "Apply the makeup fully and visibly; under-applied makeup is the most common failure. "
        "Fully cover under-eye darkness, redness and blemishes so the skin looks flawless, luminous and even, while still real skin. "
        "Eyes look bright and awake with full, defined lashes. Blush, bronzer and highlight are clearly visible and blended. "
        "Lips are crisp, even and fully colored. "
        f"{LOOK_MOODS.get(occasion, '')} Keep the same mouth shape. "
        "Keep the pose, camera angle, framing, background and lighting as they are. "
        f"{IDENTITY}"
    )
