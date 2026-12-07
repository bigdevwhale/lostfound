"""The worlds of the game: a scene and 16 hidden items each, as English art directions for Codex.

Every world is our own, only in the spirit of a popular film or game universe: no names, characters,
logos or signature props of those universes. Russian and English game texts live in tools/texts.py.
Item tuple: (id, Codex description, can lie flat at any angle).
"""

WORLDS = {
    # --- the bureau's own town -------------------------------------------------------------------
    "station": {"group": "town", "scene": None, "items": None},   # made by hand in gen_art.py / cut.py
    "attic": {"group": "town", "scene": None, "items": None},

    # --- films -----------------------------------------------------------------------------------
    "workshop": {"group": "film", "scene": """the workshop of a genius inventor at the top of a glass skyscraper at night:
long workbenches with half-built gadgets, a big mechanical arm, racks of prototype metal armour plates (plain, no emblems),
tool walls, coils of cable, monitors glowing softly (no text), city lights through tall windows""",
        "items": [("wrench", "a small chrome wrench", True), ("bolt", "a big hex bolt with a nut", True),
                  ("tube", "a glass vacuum tube", True), ("goggles", "welding goggles", True),
                  ("chip", "a green circuit board chip", True), ("screwdriver", "a red screwdriver", True),
                  ("glove", "a leather welding glove", True), ("mug", "a coffee mug, plain", False),
                  ("magnet", "a red horseshoe magnet", True), ("bulb", "an old light bulb", True),
                  ("drone", "a tiny quadcopter drone", False), ("spring", "a coiled metal spring", True),
                  ("tape", "a roll of silver duct tape", False), ("blueprint", "a rolled-up blue blueprint", True),
                  ("donut", "a glazed donut", True), ("headphones", "a pair of headphones", True)]},
    "smugglers": {"group": "film", "scene": """the cargo hold of an old battered smugglers' starship: stacked metal crates and barrels,
pipes and hanging cables, a round airlock hatch, a small round table with a board game, worn metal floor plates,
warm lamps mixed with soft blue screen glow (no text), a porthole with stars""",
        "items": [("cube", "a small glowing message cube", False), ("canteen", "a dented metal canteen", True),
                  ("dice", "a pair of odd ten-sided dice", True), ("spanner", "a strange double-ended wrench", True),
                  ("ration", "a wrapped ration bar", True), ("helmet", "a small pilot helmet, plain", False),
                  ("credit", "a stack of square metal coins", False), ("crystal", "a blue crystal shard", True),
                  ("goggles", "aviator goggles", True), ("scanner", "a handheld scanner gadget", True),
                  ("cup", "a metal cup", False), ("fuse", "a glass fuse tube", True),
                  ("map", "a holographic star chart disc", True), ("plant", "a tiny alien potted plant", False),
                  ("bolt", "a big rusty bolt", True), ("gear", "a brass gear wheel", True)]},
    "potions": {"group": "film", "scene": """a potions classroom high in an old stone castle tower: bubbling cauldrons on stands,
tall shelves of jars, bottles and vials, bundles of herbs drying from beams, an old wooden desk with open books,
candles, a stained glass window, a stuffed owl""",
        "items": [("vial", "a small corked glass vial with green liquid", True), ("quill", "a white feather quill", True),
                  ("wand", "a slender wooden wand", True), ("mortar", "a stone mortar and pestle", False),
                  ("toad", "a small ceramic toad figurine, no face details", False), ("crystalball", "a small crystal ball on a stand", False),
                  ("scroll", "a rolled parchment scroll with a ribbon", True), ("hourglass", "a small brass hourglass", False),
                  ("mushroom", "a red spotted toadstool", True), ("ink", "a bottle of ink", False),
                  ("key", "an ornate brass key", True), ("candle", "a short melted candle", False),
                  ("feather", "a long phoenix-red feather", True), ("spoon", "a long silver spoon", True),
                  ("book", "a tiny leather spell book", True), ("owl", "a small brass owl figurine", False)]},
    "dinosaurs": {"group": "film", "scene": """a paleontologists' field station hut deep in a misty jungle: tables with fossils and bones,
maps pinned up (no text), crates, a huge dinosaur skull on the floor, a jeep's front through the open door, giant fern leaves,
hanging lamps, plaster casts""",
        "items": [("fossil", "a spiral ammonite fossil", True), ("brush", "a soft excavation brush", True),
                  ("egg", "a speckled dinosaur egg", True), ("tooth", "a big fossil tooth", True),
                  ("amber", "a piece of honey-coloured amber", True), ("radio", "an old walkie-talkie", True),
                  ("hammer", "a geologist's hammer", True), ("flashlight", "a yellow flashlight", True),
                  ("hat", "a safari hat", True), ("canteen", "an army canteen", True),
                  ("feather", "a big striped feather", True), ("claw", "a curved fossil claw", True),
                  ("binoculars", "a pair of binoculars", True), ("compass", "a field compass", True),
                  ("leaf", "a fossil leaf imprint stone", True), ("syringe", "a dart tranquiliser syringe", True)]},
    "forge": {"group": "film", "scene": """a vast underground forge hall of mountain dwarves: carved stone pillars, a glowing furnace,
anvils, racks of hammers and axes, carts of ore, gems sparkling in the rock, braziers, stone stairs""",
        "items": [("ring", "a silver ring with a blue stone", True), ("gem", "a red cut gem", True), ("hammer", "a small smith's hammer", True),
                  ("tongs", "a pair of iron tongs", True), ("horn", "a carved drinking horn", True), ("pipe", "a long wooden smoking pipe", True),
                  ("lantern", "a small miner's lantern", False), ("map", "a folded old map", True), ("coin", "a big gold coin", True),
                  ("key", "a heavy iron key", True), ("pick", "a small pickaxe", True), ("helmet", "a round iron helmet", False),
                  ("mug", "a pewter beer mug", False), ("chain", "a coil of chain", True), ("bread", "a round loaf of bread", False),
                  ("dagger", "a short dagger in a sheath", True)]},
    "garage": {"group": "film", "scene": """a night street-racing garage: a classic muscle car up on a lift, red tool chests, stacks of tyres,
a workbench, engine parts, a sofa, trophies on a shelf, posters without text, warm lamps, wet asphalt through the open door""",
        "items": [("plug", "a spark plug", True), ("keys", "a car key on a keyring", True), ("wrench", "a socket wrench", True),
                  ("cap", "a baseball cap", True), ("trophy", "a small racing trophy", False), ("gauge", "a round pressure gauge", True),
                  ("cassette", "an audio cassette", True), ("sunglasses", "sunglasses", True), ("soda", "a soda can", False),
                  ("gloves", "driving gloves", True), ("dice", "fuzzy dice", True), ("piston", "an engine piston", True),
                  ("oilcan", "an oil can", False), ("flag", "a chequered flag", True), ("bracelet", "a leather wrist bracelet", True),
                  ("burger", "a burger in paper", False)]},
    "spylab": {"group": "film", "scene": """a 1960s secret service gadget laboratory: long workbenches with experimental gadgets,
a sleek sports car under a dust cover, test dummies, a briefcase, world maps on the wall (no text), rotary phones, filing cabinets""",
        "items": [("watch", "a wristwatch with a strange dial", True), ("pen", "a gold pen", True), ("lighter", "a silver lighter", True),
                  ("cufflink", "a cufflink", True), ("chip", "a casino chip", True), ("film", "a microfilm canister", True),
                  ("lipstick", "a lipstick", True), ("key", "a small safe key", True), ("glass", "a cocktail glass with an olive", False),
                  ("camera", "a tiny spy camera", True), ("passport", "a passport, no text", True), ("dart", "a tiny dart", True),
                  ("ring", "a signet ring", True), ("card", "an ace playing card", True), ("bowtie", "a black bow tie", True),
                  ("shoe", "a shoe with a hidden heel", True)]},
    "noir": {"group": "film", "scene": """a detective's office in a rainy gothic city at night: a big desk with a lamp, filing cabinets,
an evidence board with photos and red strings (no text), a coat stand, rain streaming down a tall window with stone gargoyles outside""",
        "items": [("magnifier", "a magnifying glass", True), ("badge", "a metal badge, no text", True), ("flask", "a hip flask", True),
                  ("fedora", "a fedora hat", True), ("cards", "a deck of cards", True), ("bullet", "a single brass bullet casing", True),
                  ("photo", "an old photograph", True), ("matches", "a matchbook", True), ("keys", "a ring of keys", True),
                  ("lighter", "a lighter", True), ("cup", "a coffee cup", False), ("glove", "a leather glove", True),
                  ("rose", "a red rose", True), ("whistle", "a police whistle", True), ("pocketwatch", "a pocket watch", True),
                  ("gargoyle", "a small stone gargoyle figurine", False)]},
    "pirates": {"group": "film", "scene": """a pirate captain's cabin in a wooden sailing ship: big leaded stern windows over the sea,
a table with sea charts, open chests of loot, lanterns, ropes and nets, a parrot perch, barrels, a hammock""",
        "items": [("compass", "a brass compass", True), ("doubloon", "a gold doubloon", True), ("spyglass", "a spyglass", True),
                  ("hook", "a captain's hook", True), ("bottle", "a rum bottle", True), ("skull", "a small skull candle holder", False),
                  ("pearl", "a big pearl", True), ("dagger", "a curved dagger", True), ("hat", "a tricorn hat", True),
                  ("key", "an old chest key", True), ("map", "a treasure map", True), ("feather", "a parrot feather", True),
                  ("ring", "a gold earring", True), ("shell", "a conch shell", True), ("cannonball", "a cannonball", False),
                  ("bell", "a ship's bell", False)]},
    "toys": {"group": "film", "scene": """a child's bedroom at night, moonlight and a night lamp, where toys seem alive:
shelves of toys, an open toy box, a wooden castle, a bed with a patchwork quilt, a toy rocket, a train track on the rug""",
        "items": [("top", "a spinning top", True), ("soldier", "a tin soldier", True), ("ball", "a small striped ball", True),
                  ("yoyo", "a yo-yo", True), ("block", "an alphabet block, no letters", True), ("rocket", "a toy rocket", True),
                  ("car", "a toy race car", False), ("duck", "a rubber duck, no face", False), ("crayon", "a crayon", True),
                  ("dino", "a toy dinosaur", True), ("marble", "a glass marble", True), ("whistle", "a toy whistle", True),
                  ("train", "a toy locomotive", False), ("star", "a glow-in-the-dark star", True), ("sock", "a striped sock", True),
                  ("horse", "a little toy horse", False)]},

    # --- games -----------------------------------------------------------------------------------
    "clouds": {"group": "game", "scene": """a whimsical sunny kingdom of floating islands on fluffy clouds: little brick bridges, a small castle
tower, round green hills, balloon houses, golden coins floating, ladders, flower pots, a windmill""",
        "items": [("coin", "a gold coin", True), ("star", "a golden star", True), ("key", "a golden key", True),
                  ("feather", "a white feather", True), ("flower", "a daisy", True), ("crown", "a small crown", False),
                  ("bell", "a golden bell", False), ("shell", "a snail shell", True), ("balloon", "a red balloon", False),
                  ("berry", "a strawberry", True), ("hat", "a straw hat", True), ("hammer", "a toy hammer", True),
                  ("block", "a small brick block", False), ("egg", "a spotted egg", True), ("leaf", "a green leaf", True),
                  ("gem", "a blue gem", True)]},
    "tamer": {"group": "game", "scene": """a cosy shop of a travelling creature tamer: shelves of capsule cages and jars of berries, a counter,
maps (no text), a small healing machine, little original round fluffy creatures asleep in baskets, plants, a window to a grassy road""",
        "items": [("basket", "a small round wicker creature basket with a latch", False), ("berry", "a blue berry", True), ("badge", "a metal badge", True),
                  ("egg", "a creature egg with patterns", True), ("potion", "a spray potion bottle", True), ("bell", "a little bell", True),
                  ("rope", "a coiled escape rope", True), ("candy", "a wrapped candy", True), ("stone", "a fire stone", True),
                  ("map", "a town map", True), ("cap", "a cap", True), ("feather", "a soft blue feather", True),
                  ("ribbon", "a ribbon", True), ("bowl", "a food bowl", False), ("brush", "a grooming brush", True),
                  ("bone", "a toy bone", True)]},
    "blocks": {"group": "game", "scene": """a cabin built entirely of cube blocks in a blocky voxel world: every object made of cubes,
a crafting table, stone furnaces, wooden chests, torches on walls, bookshelves, a bed, cube trees and a cube sun outside the window""",
        "items": [("pickaxe", "a blocky pickaxe", True), ("torch", "a blocky torch", True), ("diamond", "a blocky diamond", True),
                  ("apple", "a blocky apple", True), ("sword", "a blocky sword", True), ("bucket", "a blocky bucket", False),
                  ("egg", "a blocky egg", True), ("book", "a blocky book", True), ("compass", "a blocky compass", True),
                  ("bread", "a blocky bread", True), ("bone", "a blocky bone", True), ("flower", "a blocky flower", True),
                  ("fish", "a blocky fish", True), ("key", "a blocky key", True), ("cookie", "a blocky cookie", True),
                  ("arrow", "a blocky arrow", True)]},
    "ruins": {"group": "game", "scene": """the ruins of an ancient forgotten kingdom overgrown with grass and flowers: broken stone statues,
a pedestal shrine, mossy columns, a small waterfall, faint glowing blue carved patterns on stones (no letters), sunlight""",
        "items": [("horn", "a carved hunting horn", True), ("rune", "a carved stone tablet piece", True), ("heart", "a heart-shaped crystal", True),
                  ("mask", "a small wooden mask", True), ("arrow", "an arrow", True), ("mushroom", "a glowing mushroom", True),
                  ("apple", "a red apple", True), ("shield", "a small round wooden shield", False), ("bow", "a small bow", True),
                  ("seed", "a big seed pod", True), ("bottle", "an empty glass bottle", True), ("flute", "a clay flute", True),
                  ("gem", "a green gem", True), ("feather", "a hawk feather", True), ("torch", "a torch", True),
                  ("leaf", "a big leaf fan", True)]},
    "motel": {"group": "game", "scene": """a 1980s seaside motel room in a sunny city: palm trees and a pink sunset through the window,
a retro television, a bed with a patterned cover, a mini fridge, a car parked outside, a ceiling fan, a vending machine on the porch""",
        "items": [("cassette", "a cassette tape", True), ("carkeys", "car keys with a keyring", True), ("sunglasses", "sunglasses", True),
                  ("pager", "a pager", True), ("cap", "a baseball cap", True), ("soda", "a soda cup with a straw", False),
                  ("camera", "an instant camera", True), ("walkman", "a portable cassette player", True), ("dice", "dice", True),
                  ("lighter", "a lighter", True), ("ticket", "a ticket", True), ("donut", "a donut", True),
                  ("watch", "a digital watch", True), ("phone", "a cordless phone", True), ("shell", "a seashell", True),
                  ("remote", "a TV remote", True)]},
    "hunter": {"group": "game", "scene": """a monster hunter's hut in a dark forest: a weapons rack with silver swords, an alchemy table with
potions, trophies of horns and claws on the walls, herbs drying, candles, a fireplace, a map table (no text), a horse saddle""",
        "items": [("amulet", "a bear claw amulet on a cord", True), ("elixir", "a small elixir bottle", True), ("herb", "a bundle of herbs", True),
                  ("claw", "a monster claw", True), ("coin", "a silver coin", True), ("dagger", "a silver dagger", True),
                  ("book", "a bestiary book", True), ("mushroom", "a mushroom", True), ("ring", "a ring", True),
                  ("candle", "a candle", False), ("skull", "a small animal skull", True), ("horn", "a horn", True),
                  ("bomb", "a small round bomb", True), ("feather", "a raven feather", True), ("apple", "an apple", True),
                  ("cards", "a deck of plain playing cards", True)]},
    "bunker": {"group": "game", "scene": """a retro-futuristic underground bunker after the war: rounded steel doors, atomic-age appliances,
shelves of canned food, a big round vault door, a chunky computer terminal (no text), bunk beds, warm and greenish lights""",
        "items": [("cog", "a brass gear cog", True), ("can", "a tin can", False), ("radio", "a retro radio", False),
                  ("syringe", "a medical syringe", True), ("wrench", "a wrench", True), ("robot", "a small tin robot toy, no face", False),
                  ("battery", "a big battery", True), ("goggles", "goggles", True), ("tape", "a data cassette", True),
                  ("cola", "a glass cola bottle", True), ("keycard", "a keycard", True), ("fuse", "a fuse", True),
                  ("teddy", "a small teddy bear", False), ("lighter", "a lighter", True), ("pipe", "a pipe wrench", True),
                  ("watch", "an old digital wristwatch on a steel strap", True)]},
    "meadhall": {"group": "game", "scene": """a northern mead hall tavern: long wooden tables, a central fire pit, round shields on the walls,
furs, antlers, barrels of mead, a bard's stage, carved pillars, snow outside the door""",
        "items": [("horn", "a drinking horn", True), ("scroll", "a scroll", True), ("gem", "a purple gem", True), ("axe", "a small axe", True),
                  ("cheese", "a wheel of cheese", False), ("lute", "a lute", True), ("coin", "a gold coin", True), ("helmet", "a horned helmet", False),
                  ("ring", "a silver ring", True), ("mug", "a wooden mug", False), ("potion", "a red potion", True), ("bone", "a bone", True),
                  ("honeycake", "a honey cake", True), ("dagger", "a dagger", True), ("claw", "a dragon claw", True), ("apple", "an apple", True)]},
    "spacedock": {"group": "game", "scene": """the crew quarters of a future space station: a large window with a planet and stars, lockers,
glowing consoles (no text), bunks, a small galley, hanging plants under grow lamps, a spacesuit on a rack""",
        "items": [("helmet", "a space helmet", False), ("battery", "a power cell", True), ("tag", "a dog tag", True), ("tablet", "a data tablet, blank", True),
                  ("tool", "a multitool", True), ("pouch", "a food pouch", True), ("plant", "a seedling pot", False), ("cube", "a data cube", True),
                  ("glove", "a space glove", True), ("drone", "a tiny drone", False), ("pen", "a space pen", True), ("ration", "a ration bar", True),
                  ("crystal", "a glowing crystal", True), ("badge", "a mission patch", True), ("headset", "a headset", True), ("wrench", "a wrench", True)]},
    "mansion": {"group": "game", "scene": """the grand hall of a mysterious old mansion at night (spooky but not gory): a grand staircase,
dusty furniture under sheets, candelabras, a typewriter on a desk, a locked cabinet, a grandfather clock, rain on tall windows""",
        "items": [("skeletonkey", "an ornate skeleton key", True), ("flower", "a dried flower", True), ("diary", "a diary", True), ("letter", "a sealed letter with a wax seal", True),
                  ("gem", "a red jewel", True), ("musickey", "a music box winding key", True), ("lighter", "a lighter", True), ("medal", "a medal", True),
                  ("film", "a roll of film", True), ("candle", "a candle", False), ("lockpick", "lockpicks", True), ("vial", "a vial", True),
                  ("chess", "a chess piece", False), ("glasses", "spectacles", True), ("ring", "a ring", True), ("doll", "a small porcelain doll, no face details", False)]},
}

STYLE = (
    "Style: a hand-painted gouache storybook illustration, fine detail, soft believable light, "
    "muted faded vintage palette like an old children's book print. "
    "Every animal or creature is anatomically whole: exactly one head, one face, natural number of legs and eyes. "
    "Not neon, not candy colours, no decorative swirls, no sun rays, no text, no letters, no logos."
)


def universe_of(scene):
    """The universe a scene belongs to: 'potions_2' -> 'potions', 'market' -> 'station' (the town)."""
    if scene in ("market", "attic"):
        return "station"
    base = scene.rsplit("_", 1)[0] if scene[-2:] in ("_2", "_3") else scene
    return base


def scene_prompt(w, desc=None, item_descs=None):
    desc = desc or WORLDS[w]["scene"]
    names = ", ".join(item_descs or [d for _, d, _ in WORLDS[universe_of(w)]["items"]])
    return f"""Use your image generation tool to create ONE image. Do nothing else (no file copying, no code).

Image: a hidden-object game scene, seen straight from the front, landscape 3:2: {desc}.
{STYLE}
The scene is full of believable clutter that fills the whole frame from edge to edge, with lots of clear flat horizontal surfaces
where small things could lie: shelves, table tops, ledges, the floor.
Our own original world: no characters, no people, no logos, no emblems, nothing from any existing film or game.
Do NOT draw any of these small objects anywhere: {names}.
Many small details so objects can hide, but calm and readable, not chaotic. No text."""


def items_prompt(w):
    lines = "\n".join(f"{i + 1} {d}" for i, (_, d, _) in enumerate(WORLDS[w]["items"]))
    return f"""Use your image generation tool to create ONE image. Do nothing else (no file copying, no code).

Image: a sprite sheet of 16 small separate objects for a hidden-object game set in this world: {WORLDS[w]["scene"]}.
{STYLE}
Layout: 4 columns x 4 rows of equal square cells on a flat solid pure magenta (#FF00FF) background. One object per cell, centered, whole,
with clear margin; nothing touches the cell borders. No shadows on the background, no grid lines, no text.
NO faces, NO eyes, NO mouths on any object. Original designs, no logos.
Objects, left to right, top to bottom:
{lines}"""


# Two more places in every universe (the first one is WORLDS[u]["scene"]). Scene ids: u, u_2, u_3.
MORE = {
    "workshop": ["the inventor's garage lab under the skyscraper: a half-built flying suit frame (plain, no emblem) on a stand, crates of parts, a test runway with scorch marks, shelves of helmets and tools",
                 "a rooftop helipad greenhouse lounge of the inventor at sunset: glass walls, a bar counter, sofas, telescope, potted palms, drone docking stations"],
    "smugglers": ["a dusty desert market under two suns: canvas stalls full of odd machines and pots, carpets, crates, hanging lamps, a sand-worn speeder bike, domed clay houses",
                  "a dim spaceport cantina: a curved bar with strange bottles, round booths, a small stage with odd instruments, holo-free screens, smoky light"],
    "potions": ["an owl tower loft of the castle: wooden perches, straw, letters and parcels tied with string, small round windows to snowy mountains, ladders",
                "a candlelit castle library: tall bookcases with ladders, reading desks, globes, floating-free still candles, stained glass, scrolls in racks"],
    "dinosaurs": ["a ruined visitor centre overgrown by jungle: a huge skeleton display, fallen banners without text, vines, broken glass, a gift shop counter",
                  "a nursery lab for hatchlings: incubators with eggs, warm lamps, glass tanks with plants, charts without text, a white lab coat on a hook"],
    "forge": ["a feasting hall of the mountain dwarves: long stone tables, barrels of ale, a huge hearth, carved thrones, hanging banners without text, gold plates",
              "a treasure vault deep under the mountain: heaps of gold coins and goblets, chests, carved pillars, a sleeping-free empty cavern, lanterns"],
    "garage": ["a desert highway diner at night: a counter with stools, red booths, a jukebox, a pie case, muscle cars outside the windows, neon-free warm lamps",
               "an underground car meet in a parking garage: tuned cars with open hoods, folding chairs, coolers, speakers, tyre stacks, concrete pillars"],
    "spylab": ["a luxurious casino in Monaco at night: card tables, roulette, chandeliers, velvet chairs, a bar with cocktails, tall windows to the harbour",
               "a villain's volcano lair control room: a big round console, monitors without text, a piranha-free aquarium, metal stairs, a lava glow"],
    "noir": ["a rainy rooftop of the gothic city: water tanks, a big searchlight, chimneys, stone gargoyles, laundry lines, a fire escape, wet tiles",
             "a dusty old theatre backstage: costume racks, mirrors with lamps, props, ropes and sandbags, a velvet curtain, a trunk"],
    "pirates": ["a rowdy pirate tavern in a tropical port: wooden tables, barrels, nets, hanging lanterns, parrot cages, maps without text, an open door to the harbour",
                "a treasure cave on a desert island: a shallow lagoon, heaps of gold and chests, skull-free rocks, torches, a half-buried boat"],
    "toys": ["under the bed of the child's room: dust bunnies, lost toys, a forgotten lunchbox, slippers, books, a flashlight beam",
             "the attic toy box world: an old dollhouse, a rocking horse, a toy train layout with tunnels, puppets, cardboard castles"],
    "clouds": ["a sunny toy-like castle courtyard on the clouds: banners without text, a fountain, flower beds, little bridges, golden blocks, hedges",
               "a snowy mountain level of the cloud kingdom: icy platforms, a small wooden cabin, snowmen without faces, pine trees, frozen waterfall"],
    "tamer": ["a tall-grass meadow path with a wooden fence and signposts without text, a small pond, berry bushes, a tamer's camping tent, little original creatures peeking",
              "a creature hospital waiting room: a counter with a healing machine, benches, potted plants, posters without text, baskets, a bell"],
    "blocks": ["a blocky underground mine: cube ore veins, rails and minecarts, torches, ladders, wooden supports, a cube lava pool far away",
               "a blocky village market square: cube houses, a well, market stalls of cubes, cube farms, a cube bell tower"],
    "ruins": ["a misty ancient forest shrine: a giant old tree, stone lanterns, moss, a small wooden altar, glowing mushrooms, a broken sword-free pedestal",
              "a ruined desert temple hall: sand drifts, broken columns, a big carved door, sunlight beams through cracks, clay pots"],
    "motel": ["a sunny beach boardwalk in the 80s city: a lifeguard tower, roller skates rental, surfboards, a hot dog stand, palm trees",
              "a pastel nightclub lounge in the 80s: a mirror bar, a dance floor, a DJ booth with records, palm plants, sofas"],
    "hunter": ["a muddy village inn of the monster hunter world: a long bar, a notice board with papers without text, a fireplace, game tables, mugs",
               "a misty swamp camp of the hunter: a tent, a campfire, a horse saddle, drying herbs, a cart, old stone ruins in fog"],
    "bunker": ["a ruined retro-futuristic diner in the wasteland: a chrome counter, broken booths, a jukebox, sand on the floor, a rusty car outside",
               "a bunker workshop: workbenches with retro tools, a power armour frame-free empty stand, lockers, chemistry sets, a big fan"],
    "meadhall": ["a jarl's longhouse throne room: a big carved throne, a long fire, wooden pillars, shields, tapestries without text, banners",
                 "a snowy northern blacksmith yard: a forge, a grindstone, racks of axes and swords, a tanning rack, a smoking chimney, snow"],
    "spacedock": ["a space station hydroponic garden: rows of plants under grow lights, water pipes, a small pond, benches, a big window with stars",
                  "a space station hangar bay: a small shuttle, cargo containers, tool carts, fuel lines, a huge window with a planet"],
    "mansion": ["a dusty mansion library at night: tall bookcases, a fireplace, a secret-looking statue, armchairs, a globe, candles",
                "a creepy-cosy mansion kitchen: an old stove, copper pots, a long table, herbs, a cellar door, jars, rain outside"],
}

TOWN_MORE = ["a busy flea market corner in the old town square: stalls with umbrellas, tables full of old things, crates, rugs, a fountain"]


def scenes():
    """(scene id, universe, description) for every scene to draw, first scenes of every universe first."""
    out = [("market", "station", TOWN_MORE[0])]
    unis = [u for u in WORLDS if WORLDS[u]["items"]]
    out += [(u, u, WORLDS[u]["scene"]) for u in unis]
    for k in (0, 1):
        out += [(f"{u}_{k + 2}", u, MORE[u][k]) for u in unis]
    return out
