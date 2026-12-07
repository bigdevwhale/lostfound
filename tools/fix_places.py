"""Hand corrections of the automatic placement maps (the same thing design/markup.html does with a brush).
Boxes are x0, y0, x1, y1 in scene pixels. Run after tools/surfaces.py."""
from pathlib import Path
import numpy as np
from PIL import Image

IMG = Path(__file__).resolve().parent.parent / "design" / "img"
FIX = {
    "station": {
        "erase": [(1140, 440, 1536, 822), (40, 0, 240, 180), (1170, 0, 1400, 240)],   # bicycle, lamp, clock
        "stand": [(185, 724, 690, 750)],                                             # counter top
        "lie": [(445, 724, 688, 752)],
    },
    "attic": {
        "erase": [(0, 395, 160, 450), (780, 170, 1040, 290), (780, 0, 1536, 165), (0, 0, 300, 95),
                  (1090, 190, 1180, 250), (1150, 230, 1310, 300), (1380, 240, 1510, 300), (1080, 885, 1536, 920)],
        # lamp shade, frames, roof beams, mannequin, rug, window cross bar, table stretcher
    },
}
for name, f in FIX.items():
    p = IMG / f"{name}_place.png"
    m = np.array(Image.open(p).convert("RGB"))
    for x0, y0, x1, y1 in f.get("erase", []):
        m[y0:y1, x0:x1, :2] = 0
    for x0, y0, x1, y1 in f.get("stand", []):
        m[y0:y1, x0:x1, 0] = 255
    for x0, y0, x1, y1 in f.get("lie", []):
        m[y0:y1, x0:x1, :2] = 255
    Image.fromarray(m).save(p)
    print("fixed", name)
