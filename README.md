# Midnight Microwave Mug Brownie - No Egg, No Milk

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) [![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) [![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Attempt 4: a warm, fudgy brownie from a mug in five minutes,
with no egg, no milk, no butter and no oven — flour, cocoa,
sugar, oil, water and salt, mixed and microwaved in the mug
it is eaten from. Serves one.

## Angle

Attempt 1 (miso-tuna rice) sat in the field's most saturated
lanes and ranked 2915/5152. Attempt 2 (lemon-garlic red lentil
dal) moved to a near-empty lane and climbed to 951/5695.
Attempt 3 (skillet flatbread pizza) kept the fresh lane and
added craving, yet only inched to 897/6117: cheese is a fridge
item, dough means kneading, resting and rolling at midnight,
and at 944 characters the card sat at the cap. A census of
16,608 titles shows the field is almost entirely savoury —
microwave 0, chocolate 0, dessert 0, brownie 3, sweet 27,
mug 27 — so this attempt changes lane and format together:
the unserved midnight sweet craving, true shelf staples only,
one mug, three steps, and a card roughly 200 characters
shorter that a bleary-eyed cook scans in seconds. The 4:2:3
flour:cocoa:sugar ratio and microwave timing by wattage give
the specificity; the pro tip (stop while the centre still
looks wet; carryover finishes it) prevents the one real
failure, a rubbery sponge. Swaps cover no cocoa and no oil.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

The output path defaults to `/output/entry.txt` and can be
overridden with the `OUTPUT_PATH` environment variable:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Python standard library only — no dependencies to install.

## Test results

- Two runs byte-identical (`cmp` clean), run as
  `python3 -P -s main.py` to match the grader.
- Entry length: 765 characters (brief: 600–950, cap 1000),
  14 lines, pure ASCII, no trailing newline.
- SHA-256: `632a32dae1db44d21118b3e20c040f3e6e4e4765bc8d555ef794ec4b7da421eb`

## License

MIT — see [LICENSE](LICENSE).
