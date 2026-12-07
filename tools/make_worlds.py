"""Builds every world end to end with Codex: scene + item sheet -> cut -> placement map -> painted-in items.

    python tools/make_worlds.py             # all worlds, skipping finished steps
    python tools/make_worlds.py potions toys

Steps are resumable: each one is skipped when its output exists. Progress goes to stdout.
"""
import json
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_art                      # noqa: E402
import inpaint                      # noqa: E402
import surfaces                     # noqa: E402
from cut import cells, key          # noqa: E402
from worlds import WORLDS, items_prompt, scene_prompt, scenes, universe_of  # noqa: E402
from inpaint import ITEMS as TOWN_ITEMS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "art" / "raw"
IMG = ROOT / "design" / "img"


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def codex_image(name, prompt):
    dst = RAW / f"{name}.png"
    if dst.exists():
        return
    for attempt in range(3):
        r = subprocess.run([shutil.which("codex.cmd") or "codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "-"],
                           input=prompt, text=True, encoding="utf-8", capture_output=True, cwd=str(ROOT))
        p = gen_art.image_of(r.stdout + r.stderr)
        if p:
            shutil.copy(p, dst)
            log("drawn", name)
            return
        log("retry", name, attempt + 1)
    log("FAILED", name)


def cut_items(u):
    """The universe's item sheet -> design/img/items/<u>/<id>.png (the town keeps its first sheet)."""
    sheet = RAW / f"{u}_items.png"
    out = IMG / "items" / u
    if WORLDS[u]["items"] is None or not sheet.exists() or (out / f"{WORLDS[u]['items'][-1][0]}.png").exists():
        return
    out.mkdir(parents=True, exist_ok=True)
    a = np.array(Image.open(sheet).convert("RGB"))
    for (iid, _, _), c in zip(WORLDS[u]["items"], cells(key(a), 4, 4)):
        if c is not None:
            im = Image.fromarray(c); im.thumbnail((220, 220), Image.LANCZOS); im.save(out / f"{iid}.png", optimize=True)


def cut_scene(w):
    scene = RAW / f"{w}.png"
    if not scene.exists():
        return False
    if not (IMG / f"{w}.jpg").exists():
        Image.open(scene).convert("RGB").resize((1536, 1024), Image.LANCZOS).save(IMG / f"{w}.jpg", quality=90)
    if not (IMG / f"{w}_place.png").exists():
        rgb = np.array(Image.open(IMG / f"{w}.jpg").convert("RGB"))
        m, _ = surfaces.place_map(rgb)
        Image.fromarray(m).save(IMG / f"{w}_place.png")
        surfaces.check(rgb, m, w)
    return True


def main():
    only = set(sys.argv[1:])
    todo = [t for t in scenes() if not only or t[0] in only or t[1] in only]
    jobs = []
    for sid, u, desc in todo:
        descs = [d for d, _ in TOWN_ITEMS.values()] if u == "station" else None
        jobs.append((sid, scene_prompt(sid, desc, descs)))
    jobs += [(f"{u}_items", items_prompt(u)) for u in dict.fromkeys(t[1] for t in todo) if WORLDS[u]["items"]]
    log("phase A:", len(jobs), "pictures")
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda j: codex_image(*j), jobs))
    for u in dict.fromkeys(t[1] for t in todo):
        cut_items(u)
    for sid, _, _ in todo:
        if cut_scene(sid):
            log("cut + map", sid)
    log("phase B: painting items in")
    for sid, _, _ in todo:
        if not (IMG / f"{sid}_place.png").exists():
            continue
        idx = IMG / f"{sid}_patches.json"
        have = json.loads(idx.read_text(encoding="utf-8")) if idx.exists() else []
        if len(have) >= 28:
            log("patches done", sid, len(have))
            continue
        log("patches", sid)
        try:
            inpaint.run_world(sid, 2)
        except Exception as e:          # one bad scene must not stop the night
            log("PATCH ERROR", sid, e)
    log("all done")


if __name__ == "__main__":
    main()
