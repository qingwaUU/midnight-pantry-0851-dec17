"""Midnight Pantry Rescue entry, attempt 3: Skillet Flatbread Pizza.

Angle: att1 (miso-tuna rice) sat in saturated lanes and ranked
2915/5152; att2 (lemon-garlic dal, a near-empty lane) climbed to
951/5695. Att3 keeps the fresh-lane lesson and adds craving:
pizza at midnight with no yeast, no oven and no delivery, from
flour, the most universal pantry staple. Pizza and flatbread
titles are nearly absent from the field (3 and 13 of 12,357).
The card leads with a memorable 5:3 flour-to-water ratio, states
every heat, timing and visual cue, and its pro tip (sauce the
cooked side after the flip) prevents the one real failure, a
soggy centre. Shorter than att2 for a faster bleary-eyed scan.
"""

import os
from pathlib import Path

ENTRY = """Midnight Skillet Flatbread Pizza - 12 min, 1 pan, serves 1
No yeast, no oven, no delivery: crisp base, molten top.

DOUGH (5:3)
100g flour; 60ml warm water; 1/2 tsp baking powder
1/4 tsp salt; 1 tsp oil; flour for rolling
TOP
2 tbsp tomato paste + 2 tbsp water + pinch salt/sugar
1/2 tsp oregano (opt.); 40g grated cheese; chilli (opt.)

METHOD
1. Stir to a shaggy ball; knead 1 min till smooth. Rest covered 5 min - rolls thin, no fight-back.
2. Roll on floured board: 18cm round, 3mm thick, rim a touch thicker.
3. Dry pan, medium-high: base in 90 sec till blistered spots; flip.
4. Sauce thin to rim, cheese over. Lid on, low, 2-3 min till cheese melts, base crisps.
5. Rest 1 min so cheese sets; chilli over. Cut, eat hot.
Pro tip: Sauce the cooked side, after the flip - wet sauce on raw dough = soggy centre.
Swap: No cheese: garlic butter + salt. No tomato paste: 3 tbsp ketchup, skip sugar. No baking powder: still works, cracker-crisp."""

assert 600 <= len(ENTRY) <= 950, len(ENTRY)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
