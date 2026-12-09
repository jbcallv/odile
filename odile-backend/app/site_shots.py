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
    "hero-lips": {
        "aspect_ratio": "16:9",
        "prompt": "Editorial head and shoulders portrait of a woman in her late twenties with fair cool-toned skin and loose light brown hair, face placed in the right third of a wide frame, three-quarter angle, calm gaze just past the camera, wearing sheer skin and a cool blue-based red lipstick with a satin finish, soft warm window light from the left, plain warm off-white wall filling the left two thirds of the frame.",
    },
    "hero-eyes": {
        "aspect_ratio": "16:9",
        "prompt": "Editorial head and shoulders portrait of a woman in her thirties with deep brown skin and short natural hair, face placed in the right third of a wide frame, looking straight into the camera, wearing a soft bronze smudged eyeshadow and fine dark liner, bare lips with balm, soft diffused daylight, plain warm grey wall filling the left two thirds of the frame.",
    },
    "hero-cheeks": {
        "aspect_ratio": "16:9",
        "prompt": "A makeup artist's hand sweeping a soft fluffy brush of peach blush across the cheekbone of a woman in her twenties with light olive skin and dark hair tied back, her face in profile placed in the right third of a wide frame, eyes calmly closed, soft window light, plain warm linen-colored wall filling the left two thirds of the frame.",
    },
    "look-everyday": {
        "aspect_ratio": "4:5",
        "prompt": "Head and shoulders portrait of a woman in her late twenties with warm medium skin, wearing an everyday look: sheer skin tint, a soft pink cream blush, groomed brows and a nude rose lip balm, white cotton shirt, gentle smile, soft morning window light, plain off-white wall.",
    },
    "look-evening": {
        "aspect_ratio": "4:5",
        "prompt": "Head and shoulders portrait of a woman in her thirties with fair skin and dark hair in a low chignon, wearing an evening look: luminous skin, softly smoked charcoal eyes and a deep wine lip, black silk top, low warm lamplight with deep soft shadows, dark warm background.",
    },
    "look-editorial": {
        "aspect_ratio": "4:5",
        "prompt": "Head and shoulders portrait of a woman in her twenties with deep brown skin and closely cropped hair, wearing an editorial look: glossy bare lids, a single sharp graphic line of glossy red along the upper lash line, bare glowing skin, cream knit, looking directly at the camera, clean soft studio daylight, plain light grey background.",
    },
}


def shot_prompt(shot: dict) -> str:
    return f"{shot['prompt']} {FILM_STYLE}"
