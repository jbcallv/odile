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
    "Use a plain, softly lit light background. "
    "Remove blur, noise, compression artifacts and color casts, gently balance exposure and white balance, and recover fine detail "
    "in the eyes, brows, lashes, lips and skin. "
    "If her expression looks serious, tense or tired, relax it into a soft, pleasant, approachable expression with the faintest "
    "natural lift at the corners of the mouth and relaxed eyes. If she is already smiling or relaxed, keep her expression exactly. "
    "Never add a big smile or show teeth that are not already showing. Do not add or change any makeup. "
    f"{IDENTITY}"
)

LOOK_STYLES = {
    "natural": (
        "a natural look: a sheer, fresh, glowing base that still shows her skin, a soft flush of blush in {cheeks} on the apples of the cheeks, "
        "a barely-there wash of {eyes} on the lids with softly defined lashes, groomed brows, and a sheer tinted balm in {lips} with a soft sheen."
    ),
    "night_out": (
        "a hot night-out look: a luminous base, shimmery softly smoked lids in {eyes} deepened at the outer corners, defined dark lashes, "
        "warm bronzer under the cheekbones with blush in {cheeks} high on the cheeks and a glowing highlight on the cheekbones, "
        "and a juicy, glossy lip in {lips}."
    ),
    "baddie": (
        "full baddie glam: a flawless but real-looking base, a snatched contour under the cheekbones, blush in {cheeks} and a bright highlight "
        "on the cheekbones, a smoky lid in {eyes} with a deep outer corner, a sharp black winged liner and full dark lashes, "
        "sculpted brows, and a defined, very slightly overlined lip in {lips}."
    ),
}

LEGACY_OCCASIONS = {"everyday": "natural", "evening": "night_out", "editorial": "baddie"}


def look_prompt(occasion: str, colors: dict, product_names: list[str]) -> str:
    style = LOOK_STYLES[LEGACY_OCCASIONS.get(occasion, occasion)].format(**colors)
    products = f" Use the look of these products: {', '.join(product_names)}." if product_names else ""
    return (
        f"Apply professional makeup to her face: {style}{products} "
        "The makeup must be clearly visible and look professionally applied on real skin, like a high-resolution beauty photograph. "
        "Keep her expression exactly as it is. "
        f"{KEEP_FRAME} {IDENTITY}"
    )
