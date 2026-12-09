REGION_INSTRUCTIONS = {
    "lips": "Apply lipstick to the lips only, in the shade {lips}, with a natural satin finish that follows the real lip line and keeps the lip texture visible.",
    "eyes": "Apply a soft eyeshadow to the upper eyelids only, in the shade {eyes}, blended upward toward the crease. Do not change the eyes, lashes, brows or eye shape.",
    "cheeks": "Apply a sheer blush to the apples of the cheeks only, in the shade {cheeks}, blended softly so the skin texture still shows.",
}

PRESERVE = (
    "This is a close-up photo of a real person. Edit only what is described. "
    "Keep her identity exactly: same face shape, features, skin texture, pores, freckles, moles, hair and lighting. "
    "Do not smooth or retouch the skin, do not change the framing, crop, angle or image size. "
    "The result must look like an unretouched high-resolution DSLR photograph of the same person with makeup applied."
)


def region_prompt(region: str, colors: dict, product_names: list[str]) -> str:
    products = f" The products are: {', '.join(product_names)}." if product_names else ""
    return f"{REGION_INSTRUCTIONS[region].format(**colors)}{products} {PRESERVE}"
