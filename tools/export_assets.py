"""Packs the art for the app: app/src/main/assets/{index.json, texts.json, scenes/<id>/..., items/<u>/..., ui/...}.

A scene goes in only when its painted-in layers cover at least MIN_ITEMS different items (a round needs six).
Run again whenever the pipeline has finished more scenes; it rewrites what changed.

    python tools/export_assets.py
"""
import json
import shutil
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "design" / "img"
OUT = ROOT / "app" / "src" / "main" / "assets"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from worlds import WORLDS, scenes, universe_of  # noqa: E402
import inpaint  # noqa: E402

MIN_ITEMS = 8
SKIP = {"station": {"watch", "key", "bell"}}      # drawn into the station scene itself, not as layers


def webp(src: Path, dst: Path, size=None, quality=86, lossless=False):
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime and size is None:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src)
    im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
    if size:
        im.thumbnail(size, Image.LANCZOS)
    im.save(dst, "WEBP", quality=quality, lossless=lossless, method=6)


def texts():
    try:
        from texts import TEXTS
        return TEXTS
    except ImportError:                       # placeholder words until tools/texts.py exists
        out = {}
        for u, w in WORLDS.items():
            if u == "attic":
                continue
            items = w["items"] or [(k, d, l) for k, (d, l) in inpaint.ITEMS.items()]
            sc = {s: {"place": s, "clients": [["—", "…"], ["—", "…"]]} for s, uu, _ in scenes() if uu == u}
            sc.update({s: {"place": s, "clients": [["—", "…"], ["—", "…"]]} for s in ("station", "attic") if u == "station"})
            lang = {"name": u, "items": {i: [d, d] for i, d, _ in items}, "scenes": sc}
            out[u] = {"ru": lang, "en": lang}
        return out


def main():
    order = ["station", "attic"] + [s for s, _, _ in scenes()]
    index = []
    T = texts()
    for sid in order:
        u = universe_of(sid)
        pj = IMG / f"{sid}_patches.json"
        if not pj.exists() or not (IMG / f"{sid}.jpg").exists():
            continue
        patches = [p for p in json.loads(pj.read_text(encoding="utf-8")) if p["id"] not in SKIP.get(sid, set())]
        if len({p["id"] for p in patches}) < MIN_ITEMS or sid not in T[u]["ru"]["scenes"]:
            continue
        d = OUT / "scenes" / sid
        webp(IMG / f"{sid}.jpg", d / "scene.webp", quality=88)
        webp(IMG / f"{sid}.jpg", d / "thumb.webp", size=(420, 280), quality=80)
        rows = []
        for p in patches:
            name = Path(p["file"]).with_suffix(".webp").name
            webp(IMG / "patches" / p["file"], d / "patches" / name, quality=90)
            rows.append({"id": p["id"], "x": p["x"], "y": p["y"], "w": p["w"], "h": p["h"], "file": name})
        (d / "patches.json").write_text(json.dumps(rows), encoding="utf-8")
        index.append({"id": sid, "universe": u, "group": WORLDS[u]["group"]})
    # item pictures, for the silhouette tags and the cabinet
    for u in dict.fromkeys(e["universe"] for e in index):
        src = IMG / "items" if WORLDS[u]["items"] is None else IMG / "items" / u
        for f in src.glob("*.png"):
            webp(f, OUT / "items" / u / f.with_suffix(".webp").name, quality=88)
    # the screens' art
    ui = {f"tag_{i}": IMG / f"tag_{i}.png" for i in range(6)}
    ui |= {f"dog_{i}": IMG / f"dog_{i}.png" for i in range(6)}
    ui |= {f"stamp_{i}": IMG / f"stamp_{i}.png" for i in range(2)}
    ui |= {n: IMG / f"{n}.png" for n in ("btn_plate", "btn_ticket", "btn_drawer", "btn_drawer_dark", "btn_folder", "btn_bell")}
    ui |= {n: ROOT / "art" / "raw" / f"{n}.png" for n in ("ui_bureau", "ui_board", "ui_cabinet")}
    for n, f in ui.items():
        webp(f, OUT / "ui" / f"{n}.webp", size=(1024, 1536) if n.startswith("ui_") else None, quality=84)
    used = {e["universe"] for e in index}
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
    (OUT / "texts.json").write_text(json.dumps({u: t for u, t in T.items() if u in used}, ensure_ascii=False), encoding="utf-8")
    # drop scenes that fell out (e.g. after remask)
    for d in (OUT / "scenes").iterdir():
        if d.name not in {e["id"] for e in index}:
            shutil.rmtree(d)
    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
    print(f"{len(index)} scenes, {len(used)} universes, assets {size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
