"""Generates scenes, hidden-object sheets and the mascot with the Codex CLI image tool.

Codex saves images into ~/.codex/generated_images/<session>/; the image of the session named in
the run's output is copied to art/raw/<id>.png. Present files are skipped.

    python tools/gen_art.py               # everything missing
    python tools/gen_art.py station items # only these
"""
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "art" / "raw"
GEN = Path.home() / ".codex" / "generated_images"

HEAD = "Use your image generation tool to create ONE image. Do nothing else (no file copying, no code).\n\n"

STYLE = (
    "Style: a hand-painted gouache storybook illustration, fine detail, soft believable light, "
    "muted faded vintage palette (ochre, sage, dusty teal, brick red, warm greys) like an old children's book print. "
    "Not neon, not candy colours, no decorative swirls, no sun rays, no text, no letters, no logos."
)

SCENES = {
    "station": """Image: a hidden-object game scene: the left-luggage room of an old railway station, seen straight from the front, landscape 3:2.
{style}
The room is full of believable clutter that fills the whole frame from edge to edge: tall wooden shelves with numbered-looking tags (no readable text), stacked suitcases, hatboxes, trunks with straps, umbrellas in a stand, a bicycle, birdcage, coats on hooks, parcels tied with string, a big wall clock without numbers, a tiled floor, warm lamp light from the left and cool window light from the right.
Many small details everywhere so small objects can hide among them, but keep it calm and readable, not chaotic. No people, no animals, no text.""",
    "attic": """Image: a hidden-object game scene: a cosy old attic under a sloped wooden roof, seen straight from the front, landscape 3:2.
{style}
Late afternoon sun through a small round window on the right, dust in the light, a warm lamp on the left. The attic is full of believable clutter that fills the whole frame from edge to edge:
a big old wardrobe, a dresser with drawers, open shelves on the left wall with jars and boxes, stacked trunks and crates, a rocking chair with a folded blanket, a dressmaker's mannequin, a rolled rug, a rocking horse, picture frames leaning on the wall, a low wooden table, a wide plank floor.
IMPORTANT: lots of clear flat horizontal surfaces where small things could lie: shelf boards, the top of the dresser, the table top, the trunk lids, the window sill, the floor.
Do NOT draw any of these small objects anywhere: clocks or watches, keys, bells, cups or mugs, glasses, compasses, pens, mittens, seashells, toy boats, toy cars, chess pieces, pears or fruit, harmonicas, spools of thread, fans.
Many small details so objects can hide, but calm and readable, not chaotic. No people, no animals, no text.""",
}

SHEETS = {
    "ui_bureau": """Image: a portrait 2:3 background for the home screen of a cozy hidden-object game: the inside of an old city lost-and-found office, seen from the customer's side of the counter.
{style}
A wide wooden counter across the lower third (its top is empty and clear), behind it tall shelves and pigeonholes full of lost things with paper tags (no text): umbrellas, hat boxes, suitcases, a birdcage, a globe, lamps.
A small arched door with a frosted glass window in the back wall, a warm desk lamp, a brass bell. Calm and inviting. The upper middle area is quieter (a title will go there).
No people, no animals, no text, no letters.""",
    "ui_board": """Image: a portrait 2:3 background: a big cork board on an old wooden wall in a cozy lost-and-found office, seen straight from the front.
{style}
The cork board fills almost the whole picture; it is EMPTY except for a few brass pushpins scattered near the edges and a bit of twine in one corner. Soft warm light. No text, no paper, no photos.""",
    "ui_cabinet": """Image: a portrait 2:3 background: an old glass-fronted cabinet of curiosities seen straight from the front, doors open, with FIVE long EMPTY wooden shelves evenly spaced from top to bottom.
{style}
Dark polished wood, velvet backing in faded green, a small brass label holder on each shelf edge (blank), warm light. The shelves are completely empty. No text.""",
    "tags": """Image: a sprite sheet of 6 blank paper luggage tags for the UI of a cozy hidden-object game.
{style}
Layout: 3 columns x 2 rows of equal cells on a flat solid pure magenta (#FF00FF) background. One tag per cell, centered, whole, with clear margin; nothing touches the cell borders. No shadows on the background, no grid lines.
Every tag is the same shape and size, seen straight from the front, flat, LANDSCAPE (about 1.7 times wider than tall): a classic shipping tag with the two top corners cut off at 45 degrees, a round reinforced paper ring with a hole at the top centre, and a short loop of natural twine going up from the hole.
The face of every tag is EMPTY: absolutely no text, no letters, no numbers, no stamps, no drawings. Only paper texture: fibres, slightly worn edges, a soft crease or two.
Paper, left to right, top to bottom: 1 classic brown kraft, 2 cream manila, 3 faded sage green, 4 dusty blue-grey, 5 faded old pink, 6 brown kraft with a faint coffee ring stain.""",
    "stamp": """Image: a sprite sheet of 2 rubber-stamp ink marks for the UI of a cozy hidden-object game, on a flat solid pure white background.
Style: a real stamped impression of old red-brown office ink on paper: uneven ink, gaps, speckles, slightly smudged, NOT a vector shape.
Layout: 2 columns x 1 row, one mark per half, centered with margin, no other objects.
1: an EMPTY rectangular stamp frame with a double border and rounded corners, landscape about 3 times wider than tall, nothing inside it.
2: an EMPTY round stamp ring with a double border, nothing inside it.
No text, no letters, no numbers anywhere.""",
    "items": """Image: a sprite sheet of 16 small separate objects for a hidden-object game.
{style}
Layout: 4 columns x 4 rows of equal square cells on a flat solid pure magenta (#FF00FF) background. One object per cell, centered, whole, with clear margin; nothing touches the cell borders. No shadows on the background, no grid lines, no text.
NO faces, NO eyes, NO mouths on any object.
Objects, left to right, top to bottom:
1 brass pocket watch with chain, 2 old iron key, 3 round reading glasses, 4 porcelain teacup,
5 wooden toy sailboat, 6 harmonica, 7 white chess knight, 8 green pear,
9 compass, 10 fountain pen, 11 red woollen mitten, 12 small brass bell,
13 seashell, 14 spool of blue thread with a needle, 15 tin toy car, 16 paper fan.""",
    "mascot": """Image: a sprite sheet of a mascot for a cozy hidden-object game: an old, wise basset hound with long ears, a tweed flat cap and a small brass magnifying glass on a cord, warm brown and cream fur.
{style}
Layout: 3 columns x 2 rows of equal square cells on a flat solid pure magenta (#FF00FF) background. One pose per cell, centered, with clear margin, no text, no grid lines, no shadows on the background.
Exactly four legs, one tail in every pose. The same dog and palette in every cell, facing three-quarters right.
Poses: 1 sitting calmly, 2 sniffing the floor, nose down, 3 pointing with its nose and one raised front paw, 4 happy, tail wagging, mouth open, 5 holding the magnifying glass up to one eye, 6 asleep curled up.""",
}


def image_of(output):
    """The image made in the Codex session named in its output (other sessions may draw at the same time)."""
    m = re.search(r"session id:\s*([0-9a-f-]+)", output)
    if not m:
        return None
    pngs = sorted((GEN / m.group(1)).glob("*.png"), key=lambda p: p.stat().st_mtime)
    return pngs[-1] if pngs else None


def run(name, prompt):
    dst = OUT / f"{name}.png"
    if dst.exists():
        print("skip", name)
        return
    r = subprocess.run([shutil.which("codex.cmd") or "codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "-"],
                       input=HEAD + prompt.format(style=STYLE), text=True, encoding="utf-8",
                       capture_output=True, cwd=str(ROOT))
    p = image_of(r.stdout + r.stderr)
    if p is None:
        print("FAILED", name, (r.stdout + r.stderr)[-600:])
        return
    shutil.copy(p, dst)
    print("ok", name, dst)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = {**SCENES, **SHEETS}
    names = sys.argv[1:] or list(jobs)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda n: run(n, jobs[n]), names))


if __name__ == "__main__":
    main()
