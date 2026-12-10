IDENTITY = (
    "Keep her exact identity so anyone who knows her recognizes her instantly: the same bone structure, face shape, "
    "eye shape and color, nose, lips, brows, ears, skin tone, moles, freckles, hairline, hair and clothing. "
    "Do not slim, reshape, smooth or beautify anything. Keep natural skin texture."
)

KEEP_FRAME = "Keep the pose, camera angle, framing, background and lighting exactly as they are."

PORTRAIT_PROMPT = (
    "Turn this phone selfie into a sharp, clean, high-resolution head-and-shoulders portrait as if it were shot on a good camera in soft daylight. "
    "Pose her facing the camera straight on: head level and upright, eyes level and looking into the lens, face centered horizontally, "
    "the top of her head just below the top of the frame and her shoulders square and visible at the bottom. "
    "Replace the background with a plain, seamless studio wall in one solid color, softly and evenly lit, like a professional beauty campaign. "
    "Choose the wall color that best flatters her skin tone, hair and outfit from: warm ivory, soft blush pink, warm sand, warm taupe, deep espresso brown or soft charcoal grey. "
    "Light her face with soft, flattering studio light that matches the new wall. "
    "Remove blur, noise, compression artifacts and color casts, gently balance exposure and white balance, and recover fine detail "
    "in the eyes, brows, lashes, lips and skin. "
    "If her expression looks serious, tense or tired, relax it into a soft, pleasant, approachable expression with the faintest "
    "natural lift at the corners of the mouth and relaxed eyes. If she is already smiling or relaxed, keep her expression exactly. "
    "Never add a big smile or show teeth that are not already showing. Do not add or change any makeup. "
    f"{IDENTITY}"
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
