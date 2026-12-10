REGION_INSTRUCTIONS = {
    "natural": {
        "lips": "Apply a sheer tinted balm to the lips only, in the shade {lips}, with a soft natural sheen that follows the real lip line.",
        "eyes": "Apply a barely-there wash of eyeshadow to the upper eyelids only, in the shade {eyes}, with softly defined lashes.",
        "cheeks": "Apply a sheer, fresh flush of blush to the apples of the cheeks only, in the shade {cheeks}, so the skin looks healthy and glowing.",
    },
    "night_out": {
        "lips": "Apply a juicy, glossy lip to the lips only, in the shade {lips}, fully saturated with a wet-look shine that follows the real lip line.",
        "eyes": "Apply a shimmery, softly smoked eyeshadow to the upper eyelids only, in the shade {eyes}, deepened at the outer corner and blended up to the crease, with defined dark lashes.",
        "cheeks": "Sculpt the cheekbones only: a warm bronzer under the cheekbone, a flush of blush in the shade {cheeks} high on the cheek, and a glowing highlight on the top of the cheekbone.",
    },
    "baddie": {
        "lips": "Apply a full glam lip to the lips only: a defined lip liner, very slightly overlined, filled with the shade {lips} in a soft matte or glossy finish.",
        "eyes": "Apply full glam eye makeup to the upper eyelids only: a smoky eyeshadow in the shade {eyes}, deep at the outer corner, a sharp black winged liner and full dark lashes.",
        "cheeks": "Apply full glam to the cheeks only: a snatched contour under the cheekbone, blush in the shade {cheeks} high on the cheek, and a bright highlight on the top of the cheekbone.",
    },
}

LEGACY_OCCASIONS = {"everyday": "natural", "evening": "night_out", "editorial": "baddie"}

PRESERVE = (
    "This is a close-up photo of a real person. Edit only what is described. "
    "Keep her identity exactly: same face shape, features, skin texture, pores, freckles, moles, hair and lighting. "
    "Do not change the eye shape, the lip shape beyond the liner, the nose, the brows or the jaw. "
    "Do not change the framing, crop, angle or image size. "
    "The result must look like a high-resolution DSLR beauty photograph of the same person with professionally applied makeup."
)


def region_prompt(occasion: str, region: str, colors: dict, product_names: list[str]) -> str:
    style = REGION_INSTRUCTIONS[LEGACY_OCCASIONS.get(occasion, occasion)]
    products = f" The products are: {', '.join(product_names)}." if product_names else ""
    return f"{style[region].format(**colors)}{products} {PRESERVE}"
