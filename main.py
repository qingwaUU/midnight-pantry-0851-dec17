import os

TEXT = """Midnight Miso-Tuna Rice Bowl — 8 minutes, serves 1
Ingredients: 250g microwave rice pouch; 145g tin tuna in oil, drained; 80g frozen peas; 1 tbsp white miso; 2 tsp soy sauce; 1 tsp each sesame oil, honey (or sugar) and rice vinegar (or lemon juice); 1 tsp chilli crisp; 1 tsp sesame seeds (optional).
1. Whisk miso, soy, sesame oil, honey, vinegar and 2 tbsp hot water in your bowl until smooth.
2. Microwave rice (about 2 minutes), adding peas for the final 60 seconds. Tip both, steaming, over the sauce.
3. Flake tuna in large chunks on top; fold gently twice so the rice turns glossy but the tuna stays silky.
4. Rest 1 minute, scatter chilli and sesame, eat from the bowl.
Pro tip: Keep tuna off the heat (it turns chalky); dress the rice while steaming so the grains drink in the sauce.
Swap: No miso? Use 1 tbsp peanut butter + 1 tsp extra soy. Leftover rice works too: 180g + 1 tbsp water, microwaved."""

assert 600 <= len(TEXT) + 1 <= 1000, len(TEXT) + 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
