FILM_STYLE = (
    "Shot on Kodak Portra 400 35mm film with an 85mm lens, soft natural grain, gentle halation in the highlights. "
    "Beauty campaign for a modern luxury cosmetics house aimed at women in their twenties. "
    "Luminous, healthy, glowing skin with real natural texture, smooth and clean with no visible facial hair or peach fuzz. "
    "Muted warm neutrals, calm and minimal, generous negative space. "
    "Photorealistic. No text, no logos, no watermark, no visible product labels."
)

MODEL = "a strikingly beautiful, conventionally attractive young model"

RESULT = (
    "Studio beauty headshot as delivered by a makeup app: she faces the camera straight on, head level, eyes into the lens, centered, head and shoulders, "
    "soft even daylight, plain seamless {wall} background, wearing a simple {top}."
)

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
    "look-natural": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 22, warm golden-tan skin, sleek long dark hair tucked behind one ear, natural makeup: sheer glowing skin, pink cream flush, brushed-up brows, glossy rose lip. Soft genuine smile, body turned slightly to her left with her face toward the camera. White ribbed tank top. Plain solid warm ivory wall, soft window light.",
    },
    "look-soft-glam": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 22, warm golden-tan skin, sleek long dark hair tucked behind one ear, soft glam makeup that is clearly done: flawless glowing skin, warm peach-rose flush, soft bronze wash on the lids, defined fluttery lashes, lifted brushed-up brows, glossy rose-nude lip. Soft genuine smile, body turned slightly to her left with her face toward the camera. White ribbed tank top. Plain solid warm ivory wall, soft window light.",
    },
    "look-night-out-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 23, warm olive skin, glossy dark blowout waves over one shoulder, night-out makeup: shimmery bronze smoked lids, full lashes, bronzed sculpted cheekbones with a glowing highlight, juicy glossy rose-nude lip. Confident flirty half smile, three-quarter turn to her right, chin slightly down, eyes to the camera. Black satin slip, thin gold chain. Plain solid deep espresso brown wall, warm directional light.",
    },
    "look-baddie-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty portrait of {MODEL}, 24, rich medium brown skin, sleek high snatched ponytail, full baddie glam: sharp black winged liner over a smoky brown lid, full lashes, sculpted brows, snatched contour with a bright cheekbone highlight, slightly overlined glossy brown-nude lip. Bold confident look straight into the camera, face turned a little to her left. Small gold hoops, black fitted top. Plain solid warm taupe wall, clean flattering studio light.",
    },
    "natural-2": {
        "aspect_ratio": "4:5",
        "prompt": f"Close beauty portrait of {MODEL}, 21, fair skin with light freckles, strawberry blonde loose waves, fresh natural makeup with dewy skin, peach flush and clear gloss, laughing softly, looking just past the camera to the left. Cream knit. Plain solid soft blush pink wall, soft daylight.",
    },
    "night-out-2": {
        "aspect_ratio": "4:5",
        "prompt": f"Close beauty portrait of {MODEL}, 24, East Asian, porcelain skin, sleek glass-straight black hair, night-out makeup: champagne shimmer lids, soft smoky lower lash line, rosy flush, glossy cherry lip. Slight smile, face turned three-quarter to her right. Black off-shoulder top. Plain solid charcoal grey wall, soft warm key light.",
    },
    "baddie-2": {
        "aspect_ratio": "4:5",
        "prompt": f"Close beauty portrait of {MODEL}, 23, deep brown skin, long sleek middle-part bone straight hair, baddie glam: bronze cut crease, long wing, full lashes, sculpted contour, gold highlight, overlined glossy espresso lip. Confident slight smile, straight on. Gold necklace, black top. Plain solid warm sand wall, glamorous studio light.",
    },
    "artistry-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"A makeup artist's hand holding a fine lip brush, carefully lining the full lips of {MODEL}, 22, who sits calmly with eyes softly closed, close crop from nose to chin and the artist's hand and wrist, warm brown skin, glossy berry lip, soft window light, plain warm ivory background.",
    },
    "download-v2": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 23, in an ivory silk robe, holding her phone up to take a selfie by a tall sunlit window, seen from slightly behind her shoulder, her glowing face in soft profile, natural makeup, phone screen softly out of focus and blank, calm luxurious bedroom with plain walls.",
    },
    "hero-lips-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty campaign portrait of {MODEL}, 22, fair skin with a few light freckles, long glossy chestnut waves, wearing a cool blue-based red satin lipstick, dewy skin and groomed brows, a soft confident smile, face turned slightly to her left with eyes to the camera, face centered in the frame, cream silk slip top. Plain solid warm ivory wall, soft flattering studio light.",
    },
    "hero-eyes-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty campaign portrait of {MODEL}, 24, deep brown skin, long sleek braids pulled back, wearing a warm bronze smoky eye with a fine winged liner, full lashes, glowing skin and a glossy nude lip, a warm smile, straight on to the camera, face centered in the frame, small gold earrings, black top. Plain solid warm taupe wall, soft flattering studio light.",
    },
    "hero-cheeks-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty campaign portrait of {MODEL}, 23, light olive skin, long dark hair, laughing softly with eyes closed while a makeup artist's hand sweeps a fluffy brush of peach blush high on her cheekbone, three-quarter view turned to her right, face centered in the frame, glowing skin and a glossy pink lip. Plain solid soft blush pink wall, soft flattering studio light.",
    },
    "capture-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 22, glowing natural makeup, holding her phone up at arm's length to take a selfie, seen from slightly behind her shoulder so her face shows in soft three-quarter profile, phone screen blank and softly out of focus, white ribbed tank top. Plain solid warm ivory wall, soft daylight.",
    },
    "reading-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"Macro beauty close-up of the eye, brow and cheekbone of {MODEL}, 23, warm brown skin, a soft bronze shimmer on the lid, long lashes, brushed-up brow and a glowing highlight on the cheekbone, smooth luminous skin with real texture. Plain solid warm sand background, soft studio light.",
    },
    "looks-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"Close crop from nose to collarbone of {MODEL}, 22, light olive skin, applying a glossy rose lipstick with a gentle half smile, her hand with a nude manicure holding the open lipstick bullet near her lips. Plain solid soft blush pink wall, soft flattering studio light.",
    },
    "designed-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"Beauty campaign portrait of {MODEL}, 24, light olive skin, dark hair in a sleek high bun, sheer glowing skin, soft rose blush high on the cheekbones and a satin berry lip, a soft smile, face turned slightly to her right looking past the camera, white silk top. Plain solid warm ivory wall, soft flattering studio light.",
    },
    "download-v3": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 23, warm golden-tan skin, sleek long dark hair, glowing night-out makeup, smiling at her phone held in both hands at chest height, phone screen blank and turned away from the camera, black satin cami, three-quarter turn to her left. Plain solid espresso brown wall, warm flattering studio light.",
    },
    "grid-01": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 22, light olive skin, dark curtain-bang waves, natural glowing makeup, rosy balm, soft smile" + ". Natural look. " + RESULT.format(wall="warm ivory", top="white ribbed tank top"),
    },
    "grid-02": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 24, deep brown skin, sleek bun, baddie glam with sharp wing, snatched contour and glossy overlined nude lip, confident" + ". Baddie look. " + RESULT.format(wall="warm taupe", top="black fitted top"),
    },
    "grid-03": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 23, fair skin, platinum blonde blowout, night-out makeup with shimmery rose-gold lids, flushed cheeks and juicy pink gloss, slight smile" + ". Night out look. " + RESULT.format(wall="soft blush pink", top="black satin slip"),
    },
    "grid-04": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 21, East Asian, glass skin, straight black hair, natural makeup with peach flush and clear gloss, gentle smile" + ". Natural look. " + RESULT.format(wall="light grey", top="cream knit"),
    },
    "grid-05": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 24, warm brown skin, long box braids, night-out makeup with gold shimmer lids, bronzed cheeks and glossy brown lip, smiling" + ". Night out look. " + RESULT.format(wall="warm sand", top="black off-shoulder top"),
    },
    "grid-06": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 23, Latina, golden tan skin, long dark waves, baddie glam with smoky brown eyes, full lashes, sculpted cheeks and matte mauve overlined lip" + ". Baddie look. " + RESULT.format(wall="espresso brown", top="black corset top"),
    },
    "grid-07": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 22, fair freckled skin, copper red hair, natural makeup with sheer skin, coral flush and tinted balm, soft smile" + ". Natural look. " + RESULT.format(wall="warm ivory", top="white tee"),
    },
    "grid-08": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 25, South Asian, warm medium skin, glossy dark waves, night-out makeup with smoky plum lids, defined lashes, glowing highlight and berry gloss" + ". Night out look. " + RESULT.format(wall="charcoal grey", top="black satin cami"),
    },
    "grid-09": {
        "aspect_ratio": "4:5",
        "prompt": f"{MODEL}, 22, mixed race, light brown skin, slicked-back curls, baddie glam with graphic wing, contour, gold highlight and glossy brick-red lip" + ". Baddie look. " + RESULT.format(wall="warm taupe", top="black halter top"),
    },
}


def shot_prompt(shot: dict) -> str:
    return f"{shot['prompt']} {FILM_STYLE}"
