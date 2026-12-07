"""Re-derives the item layers of existing patches from art/patches/<scene>_<n>_in/out.png (no new Codex calls).

    python tools/remask.py attic station [--drop station:21 ...]
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from inpaint import IMG, WORK, CHECK, recover  # noqa: E402


def find_crop(scene, q, src):
    """Where the patch's crop came from: a template search around the stored item box."""
    g = cv2.cvtColor(scene, cv2.COLOR_RGB2GRAY)
    best = (1e18, None)
    for P in range(170, 421, 2):
        if P < max(q["w"], q["h"]):
            continue
        t = cv2.cvtColor(np.array(src.resize((P, P), Image.LANCZOS)), cv2.COLOR_RGB2GRAY)
        x0, y0 = max(0, q["x"] + q["w"] - P - 2), max(0, q["y"] + q["h"] - P - 2)
        x1, y1 = min(g.shape[1], q["x"] + P + 2), min(g.shape[0], q["y"] + P + 2)
        if x1 - x0 < P or y1 - y0 < P:
            continue
        r = cv2.matchTemplate(g[y0:y1, x0:x1], t, cv2.TM_SQDIFF_NORMED)
        v, _, loc, _ = cv2.minMaxLoc(r)
        if v < best[0]:
            best = (v, (x0 + loc[0], y0 + loc[1], P))
    return best[1]


def main():
    drop = {a.split(":")[0] + ":" + a.split(":")[1] for a in sys.argv if ":" in a}
    for name in [a for a in sys.argv[1:] if not a.startswith("--") and ":" not in a]:
        scene = np.array(Image.open(IMG / f"{name}.jpg").convert("RGB"))
        index = IMG / f"{name}_patches.json"
        out = []
        for q in json.loads(index.read_text(encoding="utf-8")):
            n = Path(q["file"]).stem.split("_")[-1]
            if f"{name}:{n}" in drop:
                (IMG / "patches" / q["file"]).unlink(missing_ok=True)
                print("dropped", name, n, q["id"])
                continue
            src = Image.open(WORK / f"{name}_{n}_in.png").convert("RGB")
            x0, y0, P = q.get("crop") or find_crop(scene, q, src)
            crop = scene[y0:y0 + P, x0:x0 + P]
            edited = np.array(Image.open(WORK / f"{name}_{n}_out.png").convert("RGB").resize((P, P), Image.LANCZOS))
            alpha, diff = recover(crop, edited)
            if alpha is None:
                print("no item", name, n, q["id"])
                continue
            ys, xs = np.nonzero(alpha > .02)
            bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
            Image.fromarray(np.dstack([edited, (alpha * 255).astype(np.uint8)])[by0:by1, bx0:bx1]).save(IMG / "patches" / q["file"])
            comp = (crop * (1 - alpha[..., None]) + edited * alpha[..., None]).astype(np.uint8)
            vis = np.hstack([crop, edited, (np.dstack([diff] * 3) * 4).clip(0, 255).astype(np.uint8), comp])
            Image.fromarray(vis).save(CHECK / f"patch_{name}_{n}.jpg")
            out.append({**q, "x": int(x0 + bx0), "y": int(y0 + by0), "w": int(bx1 - bx0), "h": int(by1 - by0), "crop": [int(x0), int(y0), int(P)]})
        index.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        print(name, len(out), "patches")


if __name__ == "__main__":
    main()
