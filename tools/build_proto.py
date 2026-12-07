"""Inlines design/img into design/proto_src.html -> design/prototype.html (one self-contained file).
Run again after a placement map changes (tools/serve.py does it on every save)."""
import base64
import re
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "design"
SCENES = {"station": ["watch", "key", "bell"], "attic": []}   # items the scene already paints


def uri(p):
    mime = "image/jpeg" if p.suffix == ".jpg" else "image/png"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def patches(scene):
    f = D / "img" / f"{scene}_patches.json"
    if not f.exists():
        return []
    return [{**q, "src": uri(D / "img" / "patches" / q["file"])} for q in json.loads(f.read_text(encoding="utf-8"))]


def build():
    img = D / "img"
    assets = {
        "scenes": {s: {"img": uri(img / f"{s}.jpg"), "place": uri(img / f"{s}_place.png"), "skip": skip, "patches": patches(s)}
                   for s, skip in SCENES.items() if (img / f"{s}_place.png").exists()},
        "items": {p.stem: uri(p) for p in sorted((img / "items").glob("*.png"))},
        "tags": [uri(img / f"tag_{i}.png") for i in range(6)],
        "stamps": [uri(img / f"stamp_{i}.png") for i in range(2)],
        "dog": [uri(img / f"dog_{i}.png") for i in range(6) if (img / f"dog_{i}.png").exists()],
    }
    src = (D / "proto_src.html").read_text(encoding="utf-8")
    fonts = (D / "fonts" / "fonts.css").read_text(encoding="utf-8")
    fonts = re.sub(r"url\(fonts/(.*?)\)", lambda m: "url(data:font/woff2;base64," +
                   base64.b64encode((D / "fonts" / m.group(1)).read_bytes()).decode() + ")", fonts)
    src = src.replace("/*FONTS*/", fonts)
    out = D / "prototype.html"
    out.write_text(src.replace("/*ASSETS*/", "const ASSETS = " + json.dumps(assets) + ";"), encoding="utf-8")
    return out


if __name__ == "__main__":
    out = build()
    print(out.name, round(out.stat().st_size / 1e6, 2), "MB")
