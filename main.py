"""Midnight Microwave Honey-Cinnamon Mug Cake - No Egg, No Oven.

A single-serving sweet for a bare midnight pantry: plain flour, sugar,
cinnamon and honey in one mug, mixed with a fork and cooked in about a
minute in the microwave. No egg, no oven, one spoon to wash.

The angle: in a field crowded with savoury rescue dinners, a warm sweet
mug cake is the thing a tired person actually wants at midnight — and it
uses only shelf-stable staples that survive in almost any kitchen.
"""

import os

ENTRY = """Midnight Microwave Honey-Cinnamon Mug Cake - No Egg, No Oven
Serves 1, 350 ml mug; 5 minutes, one spoon to wash.
You need: 4 tbsp (30 g) plain flour, 2 tbsp (24 g) sugar, 1/2 tsp baking powder, 3/4 tsp ground cinnamon, a pinch of salt, 3 tbsp (45 ml) milk or water, 1 tbsp (15 ml) neutral oil, 2 tsp honey, 1/4 tsp vanilla (optional).
1. Whisk dry ingredients in mug with fork 20 seconds, scraping bottom corners.
2. Add milk, oil, honey, vanilla; stir 30 seconds to thick batter, no dry pockets. It should ribbon off spoon, not pour.
3. Microwave on high (800 W) for 70 seconds. Top should look just set and spring back; glossy centre is right, wet needs 10 seconds more.
4. Rest 1 minute: it finishes cooking and firms up. Eat warm, straight from the mug.
Pro tip: drizzle 1 tsp honey over hot cake, wait 30 seconds; it soaks in as a glaze instead of sitting on top. No honey? Add 1 extra tsp sugar to batter, spoon jam on top."""


def main():
    """Write the recipe card to /output/entry.txt, with a local fallback."""
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
