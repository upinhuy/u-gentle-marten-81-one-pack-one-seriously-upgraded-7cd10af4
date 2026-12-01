#!/usr/bin/env python3
"""Miso-Butter Smash Ramen: one pack of instant noodles, seriously upgraded.

The program writes the complete recipe to /output/entry.txt.
The text is the whole entry: exact amounts, timed steps, two variations,
three tips. Gate: 1-1000 UTF-8 characters.
"""

import os

ENTRY = """MISO-BUTTER SMASH RAMEN

ONE PACK chicken instant noodles, sachet kept.
Broth: 1 tsp miso, 1 tsp butter, 1/2 tsp smoked paprika, 1 tsp lime juice.
Protein: 1 egg, 60 g cooked chicken, shredded.
Veg: 40 g peas + corn, 1 spring onion, sliced.
Top: 1 tsp chilli oil, 1 tsp sesame, 15 g dry noodles, crushed.

1. Boil 400 ml water, high. Save 15 g noodles; add rest, cook 2 min.
2. Stir in sachet, paprika, peas, corn; simmer 1 min.
3. Push noodles aside; crack in egg. Poach 2 min, low, lid on.
4. Toast crushed noodles, dry pan, medium, 60 sec, till golden.
5. Off heat, stir in miso, butter, lime. Bowl up; top with chicken, onion, sesame, crunch, chilli oil.

Variations: (1) Spicy peanut: 1 tbsp peanut butter for miso, extra lime. (2) Green garden: 60 g mushrooms for chicken, 30 g spinach at step 2.

Tips: (1) 3 min max: noodles finish in hot broth, never soggy. (2) Miso, butter, lime off heat: broth stays bright, not salty-flat. (3) Toppings on top, not stirred in: crunch stays crunchy."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} chars is outside 1-1000")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars")


if __name__ == "__main__":
    main()
