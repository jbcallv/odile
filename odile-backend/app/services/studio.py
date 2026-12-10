from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
import onnxruntime as ort

MODEL_PATH = Path(__file__).resolve().parent.parent / "data" / "u2netp.onnx"


@lru_cache
def segmenter() -> ort.InferenceSession:
    options = ort.SessionOptions()
    options.enable_cpu_mem_arena = False
    options.enable_mem_pattern = False
    options.intra_op_num_threads = 1
    options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_BASIC
    return ort.InferenceSession(str(MODEL_PATH), options, providers=["CPUExecutionProvider"])
WALLS = {
    "warm ivory": (236, 228, 214),
    "soft blush pink": (222, 196, 190),
    "warm sand": (214, 190, 158),
    "warm taupe": (166, 146, 128),
    "deep espresso": (78, 56, 44),
    "soft charcoal": (92, 92, 94),
}
EDGE = 2048
SEGMENT_SIZE = 320
WORK = 640


def resize_long(img, edge):
    h, w = img.shape[:2]
    s = edge / max(h, w)
    return cv2.resize(img, (round(w * s), round(h * s)), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)


def subject_mask(img):
    x = cv2.resize(img, (SEGMENT_SIZE, SEGMENT_SIZE), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    x = (x - (0.485, 0.456, 0.406)) / (0.229, 0.224, 0.225)
    model = segmenter()
    out = model.run(None, {model.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0, 0]
    out = (out - out.min()) / (out.max() - out.min() + 1e-6)
    return cv2.resize(out, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)


def guided(guide, src, r, eps):
    mean = lambda a: cv2.boxFilter(a, -1, (r, r))
    mi, mp = mean(guide), mean(src)
    a = (mean(guide * src) - mi * mp) / (mean(guide * guide) - mi * mi + eps)
    b = mp - a * mi
    return mean(a) * guide + mean(b)


def main_subject(mask):
    solid = (mask > 0.5).astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(solid)
    if count <= 1:
        return mask
    keep = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
    region = cv2.dilate((labels == keep).astype(np.uint8), np.ones((9, 9), np.uint8))
    return mask * region


def alpha_matte(img):
    small = resize_long(img, WORK * 2)
    gray = cv2.cvtColor(small, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    mask = main_subject(subject_mask(small)).astype(np.float32)
    matte = np.clip((guided(gray, mask, 9, 1e-4) - 0.18) / 0.64, 0, 1)
    return cv2.resize(matte, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_LINEAR)


def background_estimate(img, matte):
    small = resize_long(img, WORK).astype(np.float32)
    outside = (cv2.resize(matte, (small.shape[1], small.shape[0])) < 0.05).astype(np.float32)
    weight = cv2.GaussianBlur(outside, (31, 31), 0)[..., None] + 1e-4
    estimate = cv2.GaussianBlur(small * outside[..., None], (31, 31), 0) / weight
    estimate = np.clip(estimate, 0, 255).astype(np.uint8)
    return cv2.resize(estimate, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_LINEAR)


def enhance(img):
    img = resize_long(img, min(max(img.shape[:2]), 1600))
    img = cv2.fastNlMeansDenoisingColored(img, None, 4, 4, 7, 21)
    avg = img.reshape(-1, 3).mean(0)
    img = np.clip(img * (1 + 0.35 * (avg.mean() / avg - 1)), 0, 255).astype(np.uint8)
    img = resize_long(img, EDGE)
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)
    lab[..., 0] = cv2.createCLAHE(clipLimit=1.3, tileGridSize=(8, 8)).apply(lab[..., 0])
    img = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    blur = cv2.GaussianBlur(img, (0, 0), 1.4)
    return cv2.addWeighted(img, 1.55, blur, -0.55, 0)


def region_color(img, mask, top, bottom):
    rows = np.where((mask > 0.6).any(axis=1))[0]
    if not len(rows):
        return img.reshape(-1, 3).mean(0)
    y0, y1 = rows.min(), rows.max()
    a, b = int(y0 + (y1 - y0) * top), int(y0 + (y1 - y0) * bottom) + 1
    band = mask[a:b] > 0.6
    return img[a:b][band].mean(0) if band.any() else img.reshape(-1, 3).mean(0)


def luminance(color):
    return 0.2126 * color[0] + 0.7152 * color[1] + 0.0722 * color[2]


def choose_wall(img, mask):
    small = resize_long(img, WORK)
    m = cv2.resize(mask, (small.shape[1], small.shape[0]))
    hair, skin, clothes = (region_color(small, m, a, b) for a, b in ((0.0, 0.12), (0.3, 0.5), (0.85, 1.0)))
    warmth = skin[0] - skin[2]

    def score(item):
        color = item[1]
        separation = min(abs(luminance(color) - luminance(hair)), abs(luminance(color) - luminance(clothes)))
        return separation + abs(luminance(color) - luminance(skin)) * 0.4 - abs((color[0] - color[2]) - warmth) * 0.3

    return max(WALLS.items(), key=score)


def wall(shape, color):
    h, w = round(shape[0] / 8), round(shape[1] / 8)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w * 0.5) / w) ** 2 + ((yy - h * 0.35) / h) ** 2)
    light = 1.08 - 0.32 * np.clip(d, 0, 1) ** 1.4
    small = np.clip(np.array(color, np.float32)[None, None] * light[..., None], 0, 255).astype(np.uint8)
    return cv2.resize(small, (shape[1], shape[0]), interpolation=cv2.INTER_CUBIC)


STRIP = 128


def composite(img, matte, background, back):
    out = np.empty_like(img)
    for top in range(0, img.shape[0], STRIP):
        rows = slice(top, top + STRIP)
        a = matte[rows, :, None]
        subject = img[rows].astype(np.float32)
        clean = (subject - (1 - a) * background[rows]) / np.maximum(a, 0.15)
        edge = (a > 0.02) & (a < 0.98)
        np.copyto(subject, np.clip(clean, 0, 255), where=edge)
        out[rows] = np.clip(subject * a + back[rows] * (1 - a), 0, 255).astype(np.uint8)
    return out


def studio_portrait(img: np.ndarray) -> tuple[np.ndarray, str]:
    img = enhance(img)
    matte = alpha_matte(img)
    name, color = choose_wall(img, matte)
    return composite(img, matte, background_estimate(img, matte), wall(img.shape, color)), name
