"""Attempt 6 for Midnight Pantry Rescue Recipe Cards.

Angle
-----
"Midnight Microwave Cocoa-Oat Mug Pudding - No Egg, No Milk": a single
spoonable pudding made in one 350 ml mug from rolled oats, cocoa, sugar,
oil, water and salt, with an optional peanut-butter swirl or instant
coffee. It keeps the structure that judges rewarded before -- exact
amounts, a memorable ratio, microwave times by wattage, a texture cue,
swaps -- while changing the dish itself: oats give body and a pudding
texture instead of a flour batter, so this is not a reworded brownie.

History
-------
Attempt 4, "Midnight Microwave Mug Brownie - No Egg, No Milk", ranked
44/6383, the best result so far. It had a clear 4:2:3
flour:cocoa:sugar ratio, microwave timing by wattage, swaps, about 700
characters and three steps. Attempt 5, a honey-cinnamon mug cake,
regressed to 1502/6799: it turned prose-y, needed milk and honey, and
dropped the ratio and the wattage table. The lesson taken here is to
restore attempt 4's scannable specificity (ratio, wattage table, swaps,
tight length) without repeating its recipe, and to avoid attempt 5's
extra perishable ingredients.

Census
------
A census of 800 recent entry titles found the savoury lanes saturated:
noodles 238, peanut 225, chickpea 128, crispy 112, chilli 112, egg 103,
tomato 97. The sweet microwave-mug lane was empty: microwave 0, mug 0,
brownie 0, chocolate 0, cocoa 0, dessert 0, cake 8, sweet 4, oat 11.
A cocoa-oat mug pudding therefore stands apart from the noodle/peanut/
chickpea crowd while staying cheap and pantry-only.

Quantities
----------
Rolled oats run about 5 g per tablespoon, so 30 g is 6 tbsp; cocoa is
about 5 g per tablespoon (10 g = 2 tbsp); granulated sugar is about
12.5 g per tablespoon (25 g = 2 tbsp); 120 ml water is 8 tbsp. That
gives the easy tablespoon ratio oats:cocoa:sugar:water = 3:1:1:4.
Water at 120 ml to 30 g oats is deliberately on the thick side: the
card tells the cook to stop while the centre is still soupy/glossy and
rest it covered, because the oats keep absorbing and finish the set.
Mashing cocoa, sugar and oil with a little water into a paste first
("blooming" the cocoa in fat) prevents bitter dry lumps, the usual
failure of mug cocoa recipes.

Output
------
Writes ENTRY plus a trailing newline to /output/entry.txt. If that
path is not writable (for example when run locally), it falls back to
entry.txt beside this script. The ENTRY_OUTPUT environment variable
can override the target path for local testing. Pure standard library.
"""

import os

ENTRY = """Midnight Microwave Cocoa-Oat Mug Pudding - No Egg, No Milk
One 350ml mug; tbsp ratio oats:cocoa:sugar:water = 3:1:1:4.

NEED
30g/6 tbsp rolled oats, 10g/2 tbsp cocoa, 25g/2 tbsp sugar, 120ml/8 tbsp water, 1 tbsp/15ml oil, 1/8 tsp salt.

METHOD
1. Mash cocoa, sugar, oil + 2 tbsp water in the mug to a glossy paste (kills bitter lumps).
2. Stir in oats, salt, remaining water; scrape corners. Swirl in 1 tbsp peanut butter if liked.
3. Microwave uncovered: 700W 2:30, 1000W 1:45, 1200W 1:30.
4. Stop with centre soupy/glossy, edges set. Cover, rest 2 min: oats absorb the rest, setting spoon-thick. Runny? 15-sec bursts.

PRO TIP: 1/2 tsp instant coffee deepens the cocoa without tasting of coffee.
SWAPS: No cocoa: 1 tbsp peanut butter + 1/2 tsp cinnamon, 1 tbsp less water. No rolled oats: 30g instant oats, 2 tbsp less water."""


def main():
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        directory = os.path.dirname(target)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
