"""Keys out the magenta of art/raw sheets and cuts them into separate pictures for the prototype.

    python tools/cut.py
writes design/img/items/<id>.png, design/img/dog_<n>.png and design/img/<scene>.jpg
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "art" / "raw"
IMG = ROOT / "design" / "img"

ITEMS = ["watch", "key", "glasses", "teacup", "sailboat", "harmonica", "knight", "pear",
         "compass", "pen", "mitten", "bell", "shell", "thread", "car", "fan"]
SCENES = ["station"]


def key(rgb):
    """RGBA with the magenta background removed and its spill cleaned from the edges."""
    f = rgb.astype(np.float32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    m = np.minimum(r, b) - g          # how magenta a pixel is
    a = np.clip((110 - m) / 70, 0, 1)  # m >= 110 -> transparent, m <= 40 -> opaque
    # despill: pull red and blue down towards green where the pixel is magenta-ish
    spill = np.clip(m, 0, None) * (1 - a) + np.clip(m - 20, 0, None) * a * 0.6
    f[..., 0] -= spill * 0.8
    f[..., 2] -= spill * 0.8
    a8 = (a * 255).astype(np.uint8)
    a8 = cv2.erode(a8, np.ones((2, 2), np.uint8))
    out = np.dstack([np.clip(f, 0, 255).astype(np.uint8), a8])
    return out


def cells(rgba, cols, rows):
    h, w = rgba.shape[:2]
    for i in range(rows):
        for j in range(cols):
            c = rgba[i * h // rows:(i + 1) * h // rows, j * w // cols:(j + 1) * w // cols].copy()
            alpha = c[..., 3]
            n, lab, st, _ = cv2.connectedComponentsWithStats((alpha > 40).astype(np.uint8))
            if n <= 1:
                yield None
                continue
            big = st[1:, cv2.CC_STAT_AREA].max()
            keep = np.zeros_like(alpha, bool)
            for k in range(1, n):
                if st[k, cv2.CC_STAT_AREA] >= big * 0.03:
                    keep |= lab == k
            keep = cv2.dilate(keep.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
            c[..., 3] = np.where(keep, alpha, 0)
            ys, xs = np.nonzero(c[..., 3] > 10)
            p = 3
            y0, y1 = max(ys.min() - p, 0), min(ys.max() + p + 1, c.shape[0])
            x0, x1 = max(xs.min() - p, 0), min(xs.max() + p + 1, c.shape[1])
            yield c[y0:y1, x0:x1]


def main():
    (IMG / "items").mkdir(parents=True, exist_ok=True)
    sheet = np.array(Image.open(RAW / "items.png").convert("RGB"))
    for name, c in zip(ITEMS, cells(key(sheet), 4, 4)):
        if c is not None:
            im = Image.fromarray(c); im.thumbnail((220, 220), Image.LANCZOS); im.save(IMG / "items" / f"{name}.png", optimize=True)
    dog = RAW / "mascot.png"
    if dog.exists():
        d = np.array(Image.open(dog).convert("RGB"))
        for n, c in enumerate(cells(key(d), 3, 2)):
            if c is not None:
                im = Image.fromarray(c); im.thumbnail((320, 320), Image.LANCZOS); im.save(IMG / f"dog_{n}.png", optimize=True)
    tags = RAW / "tags.png"
    if tags.exists():
        t = np.array(Image.open(tags).convert("RGB"))
        for n, c in enumerate(cells(key(t), 3, 2)):
            if c is not None:
                im = Image.fromarray(c); im.thumbnail((300, 300), Image.LANCZOS); im.save(IMG / f"tag_{n}.png", optimize=True)
    st = RAW / "stamp.png"
    if st.exists():
        # white paper -> transparent; the ink keeps one red-brown colour, its strength becomes alpha
        g = np.array(Image.open(st).convert("RGB")).astype(np.float32)
        a = np.clip((235 - g.min(axis=2)) / 150, 0, 1)
        h, w = a.shape
        for n, (x0, x1) in enumerate([(0, w // 2 + w // 20), (w // 2 + w // 20, w)]):
            aa = a[:, x0:x1]
            ys, xs = np.nonzero(aa > .05)
            aa = aa[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
            rgba = np.zeros(aa.shape + (4,), np.uint8)
            rgba[..., 0], rgba[..., 1], rgba[..., 2], rgba[..., 3] = 150, 38, 30, (aa * 255).astype(np.uint8)
            im = Image.fromarray(rgba); im.thumbnail((360, 360), Image.LANCZOS); im.save(IMG / f"stamp_{n}.png", optimize=True)
    for s in SCENES:
        if (RAW / f"{s}.png").exists():
            Image.open(RAW / f"{s}.png").convert("RGB").save(IMG / f"{s}.jpg", quality=90)
    print("done")


if __name__ == "__main__":
    main()
