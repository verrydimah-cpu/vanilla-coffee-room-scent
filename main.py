"""Luxury Vanilla Coffee Room Scent Recipe entry.

Concept: a toasted-spice simmer pot -- lightly cracked whole coffee beans
(not ground, so coffee stays warm rather than bitter/dominant), a split
vanilla pod, cocoa, dark brown sugar, orange peel, cinnamon, cardamom
and clove in water. Room scent only; no skin use, no flammable solvents.

Internal tournament (14 concepts, pairwise on aroma balance, originality,
reproducibility, luxury feel):
 1 classic coffee+vanilla-extract simmer   8 brown-butter coffee jar
 2 toasted-spice vanilla-coffee simmer     9 mocha-orange simmer
 3 dry coffee/vanilla-sugar sachet        10 cardamom-rose coffee simmer
 4 muslin bag warmed on a radiator        11 toasted hazelnut coffee jar
 5 low-oven baked coffee tray             12 coconut-vanilla coffee simmer
 6 milky espresso simmer                  13 maple-vanilla coffee simmer
 7 vanilla-coffee salt jar                14 chai-coffee vanilla simmer
Dry jars/sachets (3,4,7,11) lost on scent throw and luxury; baked tray
(5) risks scorching; milk (6) spoils and muddies; rose/chai (10,14)
let spice/floral notes overwhelm vanilla-coffee; coconut/maple (12,13)
turn cloying. Classic (1) is balanced but obvious. Mocha-orange (9)
reached the final, but the toasted-spice simmer (2) beat it: dry-toasting
beans and spices first adds depth, cracked whole beans keep coffee in
harmony with vanilla, and orange/cardamom give an original bright lift
while every quantity stays exact and reproducible.
"""

import os

RECIPE = """Velvet Café Simmer Pot
Dry-toast in a small pan on medium-low heat, 90 seconds: 30g whole coffee beans, lightly cracked, 1 cinnamon stick, 3 bruised cardamom pods, 2 cloves. Tip into a pot with 750ml water, 1 split vanilla pod (seeds scraped in), 10g cocoa powder, 20g dark brown sugar, peel of 1/2 orange (no white pith), a pinch of salt.
Bring just to a simmer; hold lowest, uncovered, 45 minutes, topping up with hot water if it drops by a third. Cool, refrigerate; re-simmer once next day with 250ml water, 1 tsp vanilla extract.
Scent: silky vanilla and warm coffee first, then cocoa, caramelised sugar, a bright orange-spice lift — a quiet luxury café, never bitter or cloying.
Room scent only, not for skin. Never leave simmering unattended; keep from flame, children, pets.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
