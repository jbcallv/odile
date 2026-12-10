IDENTITY = (
    "Keep her exact identity so anyone who knows her recognizes her instantly: the same bone structure, face shape, "
    "eye shape and color, nose, lips, brows, ears, skin tone, moles, freckles, hairline, hair and clothing. "
    "Do not slim, reshape, smooth or beautify anything. Keep natural skin texture."
)

KEEP_FRAME = "Keep the pose, camera angle, framing, background and lighting exactly as they are."

PORTRAIT_PROMPT = (
    "Retouch this phone selfie into a clean, sharp, high-resolution portrait, as a careful photo retoucher would. "
    "Change only three things: remove blur, noise and compression so fine detail in the eyes, brows, lashes, lips and skin is clear; "
    "relight her face with soft, even, flattering studio light; and replace the background with a plain, seamless studio wall in one solid color. "
    "Choose the wall color that best flatters her skin tone, hair and outfit from: warm ivory, soft blush pink, warm sand, warm taupe, deep espresso brown or soft charcoal grey. "
    "Everything else must stay exactly as it is in the selfie: her pose, head angle, framing and crop, her expression, "
    "her hair (style, length, color, parting, flyaways), her clothing and accessories, her face shape, jaw, cheekbones, nose, eyes, lips, brows, "
    "skin tone, moles and freckles. Do not add makeup. Do not slim, reshape, smooth or beautify anything. "
    "The result must look like the same photo taken with a better camera in a studio."
)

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
