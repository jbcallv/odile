FILM_STYLE = (
    "Shot on Kodak Portra 400 35mm film with an 85mm lens, soft natural grain, gentle halation in the highlights. "
    "Real unretouched skin with visible pores, fine vellus hair and natural texture. "
    "Quiet luxury editorial in the spirit of a European fashion house campaign. Muted warm neutrals, calm and minimal, generous negative space. "
    "Photorealistic. No text, no logos, no watermark, no jewelry branding, no visible product labels."
)

SITE_SHOTS = {
    "hero": {
        "aspect_ratio": "16:9",
        "prompt": "Extreme close crop of a young woman's lower face and lips wearing a cool blue-based red lipstick with a satin finish, warm golden late-afternoon window light raking across one cheek, lips slightly parted, the frame placed off-center to the left with calm linen-colored background on the right.",
    },
    "capture": {
        "aspect_ratio": "4:5",
        "prompt": "A woman's hands holding a phone up near a tall sunlit window in a quiet apartment, seen from behind her shoulder, soft daylight on her fingers and wrist, sheer curtain glowing, the phone screen softly out of focus.",
    },
    "reading": {
        "aspect_ratio": "4:5",
        "prompt": "Macro close-up of a woman's eye and eyebrow with deep brown skin, bare natural lashes, soft side light from a window revealing real skin texture, calm and intimate.",
    },
    "looks": {
        "aspect_ratio": "4:5",
        "prompt": "A woman's hand with natural short nails holding an open red lipstick bullet against a folded cream linen cloth, low golden light, shallow depth of field.",
    },
    "designed": {
        "aspect_ratio": "4:5",
        "prompt": "Head and shoulders portrait of a woman in her late twenties with light olive skin and dark hair pulled back, wearing sheer skin, a soft rose blush high on the cheekbones and a satin berry lip, looking slightly away from the camera, soft window light, plain warm off-white wall.",
    },
    "artistry": {
        "aspect_ratio": "4:5",
        "prompt": "A makeup artist's hands blending cream blush onto a palette with a small brush, brushes and a few unmarked compacts on a linen-covered table, warm window light, no faces visible.",
    },
    "download": {
        "aspect_ratio": "4:5",
        "prompt": "Hands of a woman with warm brown skin holding a phone in soft morning light at a marble bathroom counter, a glass of water and a folded towel beside her, phone screen blank and out of focus.",
    },
}


def shot_prompt(shot: dict) -> str:
    return f"{shot['prompt']} {FILM_STYLE}"
