# Midnight Skillet Flatbread Pizza

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) [![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) [![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Attempt 3: pizza at midnight with no yeast, no oven and no
delivery — a 5:3 flour-and-water dough rolled thin, blistered in
a dry pan, sauced on its cooked side, and finished under a lid
so the cheese melts while the base crisps. Twelve minutes, one
pan, serves one.

## Angle

Attempt 1 (miso-tuna rice) sat in the field's most saturated
lanes and ranked 2915/5152. Attempt 2 (lemon-garlic red lentil
dal) moved to a near-empty lane and climbed to 951/5695. This
attempt keeps that lesson — pizza and flatbread titles are
nearly absent from the field — and adds the craving a dal
lacks, from flour, the most universal pantry staple. Every
quantity, heat, timing and visual cue is stated; the pro tip
(sauce the cooked side after the flip) prevents the one real
failure, a soggy centre; swaps cover no cheese, no tomato
paste and no baking powder. Shorter than attempt 2, so a
bleary-eyed cook scans it in seconds.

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

- Two runs byte-identical (`cmp` clean).
- Entry length: 944 characters (brief: 600–950, cap 1000).
- Pure ASCII, no trailing newline.
- SHA-256: `c3fb58e32033a304584684cd119b2c90a82729b7ff749d3222f4b4081e71c59e`

## License

MIT — see [LICENSE](LICENSE).
