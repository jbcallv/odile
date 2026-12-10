FILM_STYLE = (
    "Shot on Kodak Portra 400 35mm film with an 85mm lens, soft natural grain, gentle halation in the highlights. "
    "Beauty campaign for a modern luxury cosmetics house aimed at women in their twenties. "
    "Luminous, healthy, glowing skin with real natural texture, smooth and clean with no visible facial hair or peach fuzz. "
    "Muted warm neutrals, calm and minimal, generous negative space. "
    "Photorealistic. No text, no logos, no watermark, no visible product labels."
)

MODEL = "a strikingly beautiful, conventionally attractive young model"

SITE_SHOTS = {
    "capture": {
        "aspect_ratio": "4:5",
        "prompt": "A young woman's hands with a soft nude manicure holding a phone up near a tall sunlit window in a quiet apartment, seen from behind her shoulder, soft daylight on her fingers and wrist, sheer curtain glowing, the phone screen softly out of focus.",
    },
    "looks": {
        "aspect_ratio": "4:5",
        "prompt": "A young woman's hand with a glossy nude manicure holding an open red lipstick bullet against a folded cream linen cloth, low golden light, shallow depth of field.",
    },
    "artistry": {
        "aspect_ratio": "4:5",
        "prompt": "A makeup artist's hands blending cream blush onto a palette with a small brush, brushes and a few unmarked compacts on a linen-covered table, warm window light, no faces visible.",
    },
    "download": {
        "aspect_ratio": "4:5",
        "prompt": "Hands of a young woman with warm brown skin and a glossy manicure holding a phone in soft morning light at a marble bathroom counter, a glass of water and a folded towel beside her, phone screen blank and out of focus.",
    },
    "reading-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Macro beauty close-up of one eye and brow of {MODEL}, 23, with deep brown skin, long natural lashes, softly brushed-up brow and a hint of bronze shimmer on the lid, smooth luminous skin, soft side light from a window.",
    },
    "hero-lips-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Close beauty portrait of {MODEL}, 22, with fair skin, a few light freckles and long glossy chestnut waves, a soft genuine happy smile, wearing a cool blue-based red lipstick with a satin finish, dewy skin and groomed brows, cream silk slip top, face centered, soft warm window light, plain warm ivory background.",
    },
    "hero-eyes-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Close beauty portrait of {MODEL}, 24, with deep brown skin, high cheekbones and long braids pulled back, wearing a warm bronze smoky eye with a fine winged liner and a glossy nude lip, glowing skin, a warm joyful smile, looking into the camera, small plain gold earrings, face centered, soft diffused daylight, plain soft taupe background.",
    },
    "hero-cheeks-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Close beauty portrait of {MODEL}, 23, with light olive skin and long dark hair, laughing softly with her eyes closed while a makeup artist's hand sweeps a soft fluffy brush of peach blush across her cheekbone, three-quarter view, glowing skin, glossy pink lip, face centered, soft window light, plain warm ivory background.",
    },
    "look-everyday-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 22, with warm golden-tan skin and sleek long dark hair, wearing natural everyday makeup: sheer skin tint, a pink cream flush and a glossy rose lip, a bright happy smile, white ribbed tank top, soft morning sunlight, plain off-white wall.",
    },
    "look-evening-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 25, with fair porcelain skin and sleek dark hair in a low bun, wearing evening makeup: softly smoked charcoal eyes, a deep wine lip and luminous skin, a slight confident smile, thin black satin straps, warm lamplight with soft shadows, dark warm background.",
    },
    "look-editorial-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 23, with deep brown skin and a sleek short haircut, wearing editorial makeup: glossy lids, a single graphic line of glossy red along the upper lash line and glowing bare skin, a gentle smile, looking at the camera, cream knit, clean soft studio light, plain light grey background.",
    },
    "look-night-out": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 23, with warm olive skin and long glossy dark blowout waves, wearing a hot night-out look: shimmery bronze smoked lids, full fluttery lashes, sculpted bronzed cheekbones with a glowing highlight and a juicy glossy rose-nude lip, a confident flirty half smile, thin gold chain necklace, black satin slip, warm city-night lamplight with soft bokeh behind her.",
    },
    "look-baddie": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 24, with rich medium brown skin and a sleek high snatched ponytail, wearing full baddie glam: a sharp black winged liner over a smoky brown lid, full lashes, sculpted brows, a snatched contour with a bright highlight on the cheekbones and a slightly overlined glossy brown-nude lip, a bold confident look into the camera, small gold hoops, black fitted top, clean flattering studio light on a warm taupe background.",
    },
    "designed-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 24, with light olive skin and dark hair in a sleek high bun, wearing sheer skin, a soft rose blush high on the cheekbones and a satin berry lip, a soft smile, looking slightly away from the camera, white silk top, soft window light, plain warm off-white wall.",
    },
}


def shot_prompt(shot: dict) -> str:
    return f"{shot['prompt']} {FILM_STYLE}"
