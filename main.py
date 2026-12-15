import os

TEXT = (
    "FORMULA: Hero studio photo of [product] filling 80% of frame, centered on "
    "[background], [lighting] from upper left plus white fill card right, shot "
    "at [angle] with [lens], [style], sharp label, controlled reflections, "
    "soft contact shadow, true colors, no hands/props/text, square crop, crisp 4K detail. "
    "EXAMPLE: Hero studio photo of a matte-black pocket flashlight filling 80% "
    "of frame, centered on warm beige seamless paper, diffused window light "
    "from upper left plus white fill card right, shot at 45-degree "
    "three-quarter angle with 85mm lens, minimalist e-commerce style, sharp "
    "label, controlled reflections, soft contact shadow, true colors, no "
    "hands/props/text, square crop."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
