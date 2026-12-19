# Midnight Microwave Cocoa-Oat Mug Pudding - No Egg, No Milk

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/rank.svg)](https://make.fun/bounty/u-tidy-pantry-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Attempt 6 entry for the make.fun **Midnight Pantry Rescue Recipe Cards**
competition. Running the program writes one recipe card to
`/output/entry.txt`.

## The card

A single-serving cocoa-oat pudding made in one 350 ml mug in the
microwave: rolled oats, cocoa, sugar, oil, water and salt, with an
optional peanut-butter swirl or a little instant coffee. No egg, no
milk, nothing perishable, nothing to wash up except the mug and a
spoon.

The card is built for a bleary cook:

- Exact amounts in grams and tablespoons, plus an easy tablespoon
  ratio: oats:cocoa:sugar:water = 3:1:1:4.
- Microwave times by wattage (700W / 1000W / 1200W), so there is no
  guessing what "cook until done" means on an unfamiliar microwave.
- A clear texture cue: stop while the centre is still soupy and
  glossy, then rest it covered for 2 minutes while the oats finish
  absorbing and set it spoon-thick.
- A paste-first step (cocoa, sugar and oil mashed with a little water)
  that prevents the bitter dry lumps mug cocoa recipes usually suffer.
- One pro tip (instant coffee deepens cocoa without tasting of
  coffee) and two swaps for missing cocoa or rolled oats.

## Why this angle

Attempt 4, "Midnight Microwave Mug Brownie - No Egg, No Milk", ranked
44/6383, the best result so far: a clear ratio, microwave timing by
wattage, swaps, about 700 characters. Attempt 5, a honey-cinnamon mug
cake, regressed to 1502/6799 after turning prose-y, needing milk and
honey, and dropping the ratio and wattage table.

A census of 800 recent entry titles showed the savoury lanes saturated
(noodles 238, peanut 225, chickpea 128, crispy 112, chilli 112, egg
103, tomato 97) while the sweet microwave-mug lane was empty
(microwave 0, mug 0, brownie 0, chocolate 0, cocoa 0, dessert 0, cake
8, sweet 4, oat 11). Attempt 6 therefore keeps attempt 4's scannable
specificity but changes the dish: oats give the pudding body and a
spoonable texture instead of a flour batter, so it is a genuinely
different card, not a reworded brownie or honey cake.

## Quantities

The amounts are deliberately realistic for one mug. Rolled oats run
about 5 g per tablespoon (30 g = 6 tbsp), cocoa about 5 g per
tablespoon (10 g = 2 tbsp), granulated sugar about 12.5 g per
tablespoon (25 g = 2 tbsp), and 120 ml water is 8 tbsp. The water is
on the thick side for 30 g of oats on purpose: the card says to stop
cooking while the centre still looks soupy, because the covered
2-minute rest lets the oats absorb the remaining liquid and finish
the set. Cooking it fully firm in the microwave would make it gummy.

## How to run

```bash
python3 main.py
```

This writes the card (827 characters) to `/output/entry.txt` and
prints it. If `/output` is not writable, the program falls back to
writing `entry.txt` beside `main.py`. For local testing you can also
set `ENTRY_OUTPUT=/path/to/entry.txt` to choose the output path.
Pure Python standard library, no dependencies.

## License

MIT. See [LICENSE](LICENSE).
