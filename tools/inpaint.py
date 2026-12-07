"""Has Codex paint hidden items INTO a scene, patch by patch, and recovers each item's mask.

For each placement: a square crop of the scene around a support spot is sent to Codex with
"paint one <item> here, change nothing else"; the answer is scaled back, compared with the crop,
and the changed blob in the middle becomes the item (with its shadow), feathered at the edges.

    python tools/inpaint.py attic 6                 # 6 random placements
    python tools/inpaint.py attic teacup:820:384    # an item at a spot (the point its base rests on)

writes design/img/patches/<scene>_<n>.png (RGBA), appends to design/img/<scene>_patches.json,
and art/check/patch_<scene>_<n>.jpg (crop | Codex | used layer) for review.
"""
import json
import random
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "design" / "img"
WORK = ROOT / "art" / "patches"
CHECK = ROOT / "art" / "check"
GEN = Path.home() / ".codex" / "generated_images"

ITEMS = {
    "watch": ("a small brass pocket watch with a chain", True), "key": ("a small old iron key", True),
    "glasses": ("a pair of small round reading glasses", True), "teacup": ("a small porcelain teacup with a floral pattern", False),
    "sailboat": ("a small wooden toy sailboat", False), "harmonica": ("a small harmonica", True),
    "knight": ("a small white chess knight", False), "pear": ("a green pear", False),
    "compass": ("a small brass compass", True), "pen": ("an old fountain pen", True),
    "mitten": ("a single red knitted mitten", True), "bell": ("a small brass hand bell", False),
    "shell": ("a scallop seashell", True), "thread": ("a spool of blue thread with a needle", False),
    "car": ("a small tin toy car", False), "fan": ("a small folded paper fan", True),
}
SKIP = {"station": {"watch", "key", "bell"}}


def items_of(name):
    """id -> (Codex description, can lie) for a world; the town scenes use the first sheet."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from worlds import WORLDS, universe_of
    w = WORLDS.get(universe_of(name))
    if w and w["items"]:
        return {i: (d, lie) for i, d, lie in w["items"]}
    return ITEMS


def image_of(output):
    m = re.search(r"session id:\s*([0-9a-f-]+)", output)
    if not m:
        return None
    pngs = sorted((GEN / m.group(1)).glob("*.png"), key=lambda p: p.stat().st_mtime)
    return pngs[-1] if pngs else None


def forget(sid):
    """Removes the picture and the log Codex kept for one session of ours, once the picture is copied out:
    ~10 MB a call, and a night of patches would fill the disk. Only that session's own files are touched."""
    import datetime
    shutil.rmtree(GEN / sid, ignore_errors=True)
    for d in (datetime.date.today(), datetime.date.today() - datetime.timedelta(days=1)):
        for f in (Path.home() / ".codex" / "sessions" / d.strftime("%Y/%m/%d")).glob(f"rollout-*-{sid}.jsonl"):
            f.unlink(missing_ok=True)


def codex_edit(src, prompt):
    r = subprocess.run([shutil.which("codex.cmd") or "codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only",
                        "-i", str(src), "-"], input=prompt, text=True, encoding="utf-8", capture_output=True, cwd=str(ROOT))
    return image_of(r.stdout + r.stderr)


def prompt_for(desc, lying):
    how = "lying on the surface" if lying else "standing on the surface"
    return f"""Use your image generation tool to EDIT the attached image. Do nothing else (no file copying, no code).

The attached image is a crop of a hand-painted gouache storybook illustration (a hidden-object game scene).
Paint exactly ONE new object into it: {desc}, {how} near the centre of the picture, resting naturally on the flat surface there.
It must look like it was painted by the same artist at the same time: the same brush texture, the same muted palette,
the same light direction and colour, a soft contact shadow, slightly dusty, it may be partly tucked behind or among nearby things.
Make it small: about one fifth of the picture width. It should be findable but not stand out.
Keep EVERYTHING else exactly as it is: same framing, same scale, no zoom, no crop, no other changes, no text."""


def spots(name, kind):
    m = np.array(Image.open(IMG / f"{name}_place.png").convert("RGB"))
    ch = 1 if kind == "lie" else 0
    ys, xs = np.nonzero(m[..., ch] > 127)
    return xs, ys, m[..., 2]


def plan(name, n, each=0, have=()):
    """n random placements, or `each` per item (one more for the teacup pair) minus those already made."""
    used = [(h["x"] + h["w"] // 2, h["y"] + h["h"]) for h in have]
    items = items_of(name)
    ids = [i for i in items if i not in SKIP.get(name, ())]
    want = []
    if each:
        for i in ids:
            want += [i] * max(0, each + (i == "teacup") - sum(h["id"] == i for h in have))
        n = len(want)
    out = []
    for _ in range(n * 300):
        if len(out) == n:
            break
        it = want[len(out)] if each else random.choice(ids)
        lying = items[it][1] and random.random() < .5
        xs, ys, near = spots(name, "lie" if lying else "stand")
        if not len(xs):
            continue
        k = random.randrange(len(xs))
        x, y = int(xs[k]), int(ys[k])
        if any(abs(x - ux) < 95 and abs(y - uy) < 80 for ux, uy in used):
            continue
        used.append((x, y))
        out.append((it, x, y, lying))
    return out


def recover(crop, edited):
    """The item = the changed blob nearest the centre; returns an alpha mask 0..1."""
    a = cv2.cvtColor(crop, cv2.COLOR_RGB2LAB).astype(np.float32)
    b = cv2.cvtColor(edited, cv2.COLOR_RGB2LAB).astype(np.float32)
    d = np.linalg.norm(cv2.GaussianBlur(a, (0, 0), 1.5) - cv2.GaussianBlur(b, (0, 0), 1.5), axis=2)
    ch = (d > 14).astype(np.uint8)
    ch = cv2.morphologyEx(ch, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    ch = cv2.morphologyEx(ch, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(ch)
    P = crop.shape[0]
    best, score = 0, 0
    for k in range(1, n):                 # the strongest change near the centre, not just the nearest speck
        if st[k, cv2.CC_STAT_AREA] < (P * .03) ** 2:
            continue
        dist = np.hypot(cen[k][0] - P / 2, cen[k][1] - P / 2)
        sc = d[lab == k].sum() / (1 + (dist / (P * .3)) ** 2)
        if sc > score:
            best, score = k, sc
    if not best:
        return None, d
    m = (lab == best).astype(np.uint8)
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    alpha = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.2)
    return np.clip(alpha * 1.25, 0, 1), d


def make(name, n, job):
    it, x, y, lying = job
    scene = np.array(Image.open(IMG / f"{name}.jpg").convert("RGB"))
    near = np.array(Image.open(IMG / f"{name}_place.png"))[y, x, 2] / 255
    size = 34 + 62 * near
    P = int(np.clip(size * 4.2, 170, 420))
    cx, cy = x, int(y - size * .35)
    x0, y0 = int(np.clip(cx - P // 2, 0, scene.shape[1] - P)), int(np.clip(cy - P // 2, 0, scene.shape[0] - P))
    crop = scene[y0:y0 + P, x0:x0 + P].copy()
    WORK.mkdir(parents=True, exist_ok=True)
    src = WORK / f"{name}_{n}_in.png"
    Image.fromarray(crop).resize((1024, 1024), Image.LANCZOS).save(src)
    got = codex_edit(src, prompt_for(items_of(name)[it][0], lying))
    if got is None:
        print("FAILED", name, n, it)
        return None
    out = WORK / f"{name}_{n}_out.png"
    shutil.copy(got, out)
    forget(got.parent.name)
    got = out
    edited = np.array(Image.open(got).convert("RGB").resize((P, P), Image.LANCZOS))
    alpha, diff = recover(crop, edited)
    CHECK.mkdir(parents=True, exist_ok=True)
    vis = np.hstack([crop, edited, (np.dstack([diff] * 3) * 4).clip(0, 255).astype(np.uint8)])
    if alpha is None:
        Image.fromarray(vis).save(CHECK / f"patch_{name}_{n}.jpg")
        print("no item found", name, n, it)
        return None
    ys, xs = np.nonzero(alpha > .02)
    bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    layer = np.dstack([edited, (alpha * 255).astype(np.uint8)])[by0:by1, bx0:bx1]
    (IMG / "patches").mkdir(parents=True, exist_ok=True)
    f = f"{name}_{n}.png"
    Image.fromarray(layer).save(IMG / "patches" / f)
    comp = (crop * (1 - alpha[..., None]) + edited * alpha[..., None]).astype(np.uint8)
    Image.fromarray(np.hstack([vis, comp])).save(CHECK / f"patch_{name}_{n}.jpg")
    hit = (alpha > .5).astype(np.uint8)
    print("ok", name, n, it, "area", int(hit.sum()))
    return {"id": it, "file": f, "x": int(x0 + bx0), "y": int(y0 + by0), "w": int(bx1 - bx0), "h": int(by1 - by0),
            "crop": [int(x0), int(y0), int(P)]}


def run_world(name, each=2):
    sys.argv = ["inpaint", name, f"each{each}"]
    main()


def main():
    name, rest = sys.argv[1], sys.argv[2:]
    index = IMG / f"{name}_patches.json"
    have = json.loads(index.read_text(encoding="utf-8")) if index.exists() else []
    if len(rest) == 1 and rest[0].startswith("each"):
        jobs = plan(name, 0, int(rest[0][4:]), have)
    elif len(rest) == 1 and rest[0].isdigit():
        jobs = plan(name, int(rest[0]), 0, have)
    else:
        jobs = [(a, int(b), int(c), items_of(name)[a][1]) for a, b, c in (r.split(":") for r in rest)]
    print(len(jobs), "jobs:", " ".join(j[0] for j in jobs), flush=True)
    start = max([int(Path(h["file"]).stem.split("_")[-1]) for h in have] + [-1]) + 1
    with ThreadPoolExecutor(int(__import__('os').environ.get('LF_THREADS', 4))) as ex:
        res = list(ex.map(lambda a: make(name, start + a[0], a[1]), enumerate(jobs)))
    have += [r for r in res if r]
    index.write_text(json.dumps(have, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(have), "patches in", index.name)


if __name__ == "__main__":
    main()
