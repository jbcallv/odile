IDENTITY = (
    "Keep her exact identity so anyone who knows her recognizes her instantly: the same bone structure, face shape, "
    "eye shape and color, nose, lips, brows, ears, skin tone, moles, freckles, hairline, hair and clothing. "
    "Do not slim, reshape, smooth or beautify anything. Keep natural skin texture."
)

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
    "Keep her expression. Do not slim, smooth, reshape, de-age, beautify or idealize her in any way, and do not add makeup. "
    "Only the photo quality, the lighting and the background should change."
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


def makeup_prompt(occasion: str, plan: dict, correction: str = "") -> str:
    avoid = "; ".join(plan["avoid"])
    fix = f" Corrections from the art director: {correction}" if correction else ""
    return (
        f"Apply this {OCCASION_NAMES[occasion]} makeup, designed for her by a senior makeup artist, at intensity {plan['intensity']} of 5. "
        f"Lead with: {plan['focus']} "
        f"Base: {plan['base']} Brows: {plan['brows']} Eyes: {plan['eyes']} Cheeks: {plan['cheeks']} Lips: {plan['lips']} "
        f"Avoid: {avoid}.{fix} "
        "The makeup must be clearly visible and look professionally applied on real skin, like a high-resolution beauty photograph. "
        "Keep her expression exactly as it is. "
        f"{KEEP_FRAME} {IDENTITY}"
    )
