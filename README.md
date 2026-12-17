# Lemon-Garlic Red Lentil Dal

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) [![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9) [![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/qingwaUU/midnight-pantry-0851-dec17/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

A 15-minute, one-pot midnight rescue: red lentils, water and turmeric collapse into a thick dal, finished with a sizzling garlic-cumin tadka and lemon added off the heat. No soak, no stock, no shop trip.

## Angle

The previous entry (a miso-tuna rice bowl) sat in the most crowded lane of the field, alongside peanut noodles, chickpea, chilli-crisp and pasta cards. This iteration moves to a nearly empty lane — lemon dal with a tadka — while keeping the brief's core promise: true pantry staples, exact ratios (100g lentils : 350ml water = 1:3.5), unambiguous heat and timing for a bleary-eyed cook, one real pro tip (pull the garlic early; it keeps cooking in the hot oil and browned garlic turns bitter), and rescue swaps for missing lemon or mustard seed. The card is scannable in seconds: labelled ingredients, four numbered steps, pro tip, swaps.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

The output path defaults to `/output/entry.txt` and can be overridden with the `OUTPUT_PATH` environment variable:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Python standard library only — no dependencies to install.

## Test results

Verified locally with two runs (`OUTPUT_PATH` pointed at two temp files):

- Both outputs byte-identical (`cmp` clean).
- Entry length: 940 characters / 940 bytes (within the 600–950 brief; no trailing newline).
- Pure ASCII: yes.
- SHA-256: `9c83dc5783def2fcb3b72576d73ce3e0f5e2ad33377a90359444fc692fd5ae19`

## License

MIT — see [LICENSE](LICENSE).
