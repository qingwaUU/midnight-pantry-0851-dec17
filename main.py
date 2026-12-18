"""Midnight Pantry Rescue entry, attempt 4: Microwave Mug Brownie.

Angle: att1 (miso-tuna rice) sat in saturated lanes and ranked
2915/5152; att2 (lemon-garlic dal, a near-empty lane) climbed to
951/5695; att3 (skillet flatbread pizza, fresh lane plus craving)
only inched to 897/6117. The curve has flattened, so att4 changes
lane and format together. A census of 16,608 titles shows the
field is almost entirely savoury: microwave 0, chocolate 0,
dessert 0, brownie 3, sweet 27, mug 27. The midnight sweet
craving is unserved. This card also drops att3's hidden costs:
no cheese or other fridge item, no kneading, resting or rolling,
and no stove or oven. Flour, cocoa, sugar, oil, water and salt
are true shelf staples. At roughly 200 characters shorter than
att2 and att3, with one mug and three steps, it answers the
judge brief's note that a card a sleepy cook can scan in seconds
reads better than a long one. Specificity comes from the 4:2:3
flour:cocoa:sugar ratio and microwave timing by wattage, the
variable mug-cake recipes usually omit. The pro tip (stop while
the centre still looks wet; carryover finishes it) prevents the
one real failure, a rubbery sponge.
"""

import os
from pathlib import Path

ENTRY = """Midnight Microwave Mug Brownie - 5 min, 1 mug, serves 1
No egg, no milk, no oven: warm fudge, molten centre.

IN A 350ML MUG (4:2:3)
4 tbsp flour; 2 tbsp cocoa; 3 tbsp sugar
1/8 tsp baking powder; pinch salt; pinch instant coffee (opt.)
3 tbsp water or milk; 2 tbsp neutral oil; 1/4 tsp vanilla (opt.)

METHOD
1. Fork dry till no cocoa lumps; add wet, stir 20 sec till no dry flour.
2. Microwave: 70 sec at 1000W (90 sec at 700W, 55 sec at 1200W).
3. Rest 2 min in the mug, then eat warm with a spoon.
Pro tip: Stop while the centre still looks wet and glossy: carryover sets it to fudge; 10 sec too long = rubber sponge.
Swap: No cocoa: +1 tbsp flour, 1/2 tsp cinnamon (blondie). No oil: melted butter. Swirl 1 tsp peanut butter on top before cooking; do not stir."""

assert 600 <= len(ENTRY) <= 950, len(ENTRY)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
