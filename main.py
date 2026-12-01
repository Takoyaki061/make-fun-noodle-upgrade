#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe (a single pack) to
/output/entry.txt: exact amounts for the broth boost, protein, vegetables,
egg and toppings; timed cooking steps; two variations; three tips.
Stdlib only.
"""

import os

RECIPE = """MISO-BUTTER RAMEN BOWL (1 pack instant noodles)
Broth boost: 1 tbsp white miso, 1 tbsp butter, 1 tsp soy sauce, 1/2 tsp sesame oil. Protein: 1 egg. Veg: 2 tbsp sweetcorn, 1 spring onion, sliced. Toppings: 1 tsp toasted sesame seeds, a pinch of chilli flakes.
1. Boil 500 ml water; lower the egg in and soft-boil 6 min on medium heat, then cool in cold water and halve.
2. Cook noodles in the same water 2 min on high, then drain, keeping 150 ml of the water.
3. Stir miso, butter, soy sauce and sesame oil into the hot water until the butter melts and the broth turns cloudy and rich.
4. Return noodles 30 sec on low heat to coat. Top with egg, corn, spring onion, sesame and chilli.
Variations: add a knob of ginger and swap corn for mushrooms; or stir in 1 tsp gochujang for heat.
Tips: 1) Never boil miso hard — it dulls the flavour; stir it in off a rolling boil. 2) Drain the noodles well so the broth stays rich, not watery. 3) Serve at once; the butter sets as the bowl cools."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
