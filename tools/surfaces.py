"""Finds where things can rest in a scene: depth (Depth Anything V2, ONNX) -> upward-facing surfaces.

    python tools/surfaces.py station attic

writes design/img/<scene>_place.png, the placement map the game reads:
  R = stand  (an item's bottom may rest on this pixel: shelf boards, table tops, floor)
  G = lie    (wide flat areas where a dropped item may lie at any angle)
  B = nearness 0..255 (relative inverse depth; items are drawn bigger where it is high)
and art/check/<scene>_place.jpg, the map over the picture for a look.
Corrections painted in design/markup.html are saved as design/img/<scene>_place.png too and win.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
import onnxruntime as ort
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "tools" / "models" / "depth_anything_v2_small.onnx"
IMG = ROOT / "design" / "img"
CHECK = ROOT / "art" / "check"


def depth(rgb):
    """Relative inverse depth (bigger = closer), same size as rgb."""
    h, w = rgb.shape[:2]
    iw, ih = 14 * 66, 14 * 44                       # 924 x 616, keeps 3:2
    x = cv2.resize(rgb, (iw, ih), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    x = x.transpose(2, 0, 1)[None].astype(np.float32)
    s = ort.InferenceSession(str(MODEL), providers=["CPUExecutionProvider"])
    d = s.run(None, {"pixel_values": x})[0][0]
    return cv2.resize(d, (w, h), interpolation=cv2.INTER_CUBIC)


def flat_top(lab, k, s):
    """A real support has a straight, nearly level top edge; the top contour of a lamp shade, a clock,
    a hat, a bicycle frame or ivy is curved, slanted or ragged. Thick areas (floor, table tops) pass."""
    x, y, w, h = s[cv2.CC_STAT_LEFT], s[cv2.CC_STAT_TOP], s[cv2.CC_STAT_WIDTH], s[cv2.CC_STAT_HEIGHT]
    m = lab[y:y + h, x:x + w] == k
    cols = np.nonzero(m.any(0))[0]
    thick = np.median(m[:, cols].sum(0))
    if thick >= 28:
        return True
    top = m[:, cols].argmax(0).astype(np.float32)
    a, b = np.polyfit(cols, top, 1)
    for _ in range(2):                      # refit on the straight part: a vase standing on the counter breaks the edge
        r = np.abs(top - (a * cols + b)); keep = r <= np.percentile(r, 70)
        a, b = np.polyfit(cols[keep], top[keep], 1)
    resid = np.percentile(np.abs(top - (a * cols + b)), 70)
    cover = len(cols) / w                  # a bicycle frame leaves gaps between its bars
    return abs(a) < 0.12 and resid < 2.5 and cover > 0.8


def place_map(rgb):
    d = depth(rgb)
    d = (d - d.min()) / (d.max() - d.min() + 1e-6) + 0.05
    ds = cv2.GaussianBlur(d, (0, 0), 2.5)
    gy = cv2.Sobel(ds, cv2.CV_32F, 0, 1, ksize=5) / ds    # nearer as you go down -> a floor-like surface
    gx = cv2.Sobel(ds, cv2.CV_32F, 1, 0, ksize=5) / ds
    gy = cv2.GaussianBlur(gy, (0, 0), 1.5)
    t = np.percentile(np.abs(gy), 75)
    up = (gy > t * 1.1) & (np.abs(gx) < gy * 1.6)
    # depth edges (a near object over a far wall) also give gy > 0 for a few px; drop the very strongest
    up &= gy < np.percentile(gy, 99.6)
    up = cv2.morphologyEx(up.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(up)
    stand = np.zeros_like(up)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_WIDTH] >= 40 and st[k, cv2.CC_STAT_AREA] >= 300 and flat_top(lab, k, st[k]):
            stand[lab == k] = 1
    lie = cv2.morphologyEx(stand, cv2.MORPH_OPEN, np.ones((31, 61), np.uint8))   # wide areas only
    near = np.clip(d / d.max() * 255, 0, 255).astype(np.uint8)
    return np.dstack([stand * 255, lie * 255, near]).astype(np.uint8), d


def check(rgb, m, name):
    CHECK.mkdir(parents=True, exist_ok=True)
    v = rgb.astype(np.float32) * 0.55
    v[m[..., 0] > 0] = v[m[..., 0] > 0] * 0.4 + np.array([255, 120, 40]) * 0.6
    v[m[..., 1] > 0] = v[m[..., 1] > 0] * 0.4 + np.array([60, 220, 120]) * 0.6
    Image.fromarray(v.astype(np.uint8)).save(CHECK / f"{name}_place.jpg", quality=85)
    Image.fromarray(m[..., 2]).save(CHECK / f"{name}_depth.png")


def main():
    for name in sys.argv[1:]:
        src = IMG / f"{name}.jpg"
        rgb = np.array(Image.open(src).convert("RGB"))
        m, _ = place_map(rgb)
        Image.fromarray(m).save(IMG / f"{name}_place.png")
        check(rgb, m, name)
        print(name, "stand %.1f%%" % (m[..., 0].mean() / 2.55), "lie %.1f%%" % (m[..., 1].mean() / 2.55))


if __name__ == "__main__":
    main()
