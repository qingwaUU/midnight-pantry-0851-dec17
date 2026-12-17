"""Midnight Pantry Rescue entry: Lemon-Garlic Red Lentil Dal.

Angle: leave the saturated peanut-noodle / chickpea / chilli-crisp /
miso / tuna / pasta lanes (the previous miso-tuna bowl ranked mid-pack)
for a nearly empty lane -- lemon dal with a garlic tadka. Red lentils
need no soak and no stock, collapse in 12-14 minutes at an exact
1:3.5 lentil-to-water ratio, and take their flavour from a 1-minute
sizzling tempering plus lemon added off the heat. Every quantity,
heat level and timing is stated so a bleary-eyed cook never guesses.
"""

import os
from pathlib import Path

ENTRY = """Lemon-Garlic Red Lentil Dal - 15 min, one pot, serves 1
No soak, no stock: lentils collapse under garlic oil.

INGREDIENTS
100g red lentils (1/2 cup), rinsed; 350ml water (1:3.5)
1/2 tsp turmeric; 3/4 tsp salt; 1 tbsp oil/ghee
1 tsp cumin seeds; 1/2 tsp mustard seeds (opt.)
2 garlic cloves, sliced; 1 dried chilli or 1/4 tsp flakes
1 tbsp lemon juice (1/2 lemon); toast/rice

METHOD
1. Lentils, water, turmeric: boil, skim, simmer low, lid ajar, 12-14 min, stir twice, till falling apart.
2. Salt in; whisk 20 sec: half creamy, half whole, pours like porridge. Splash water if stiff.
3. Tadka: oil, pan, medium. Seeds 20 sec till popping; garlic+chilli 30-45 sec, pale gold.
4. Pour sizzling oil over dal; lid 1 min. Lemon off heat. Taste: salt, then lemon.
Pro tip: Pull garlic early - it cooks on in hot oil; browned is bitter. Lemon last stays bright.
Swap: No lemon: 1 tsp vinegar. No mustard: double cumin. Leftovers: loosen, re-salt."""

assert 600 <= len(ENTRY) <= 950, len(ENTRY)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
