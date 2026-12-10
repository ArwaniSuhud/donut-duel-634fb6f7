#!/usr/bin/env python3
"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

The recipe is a complete, beginner-friendly yeast donut with exact
amounts, timed steps, frying temperature, and a brown-butter maple glaze.
The program writes the text directly to /output/entry.txt (no temp file,
no rename) and leaves the file world-readable (mode 0644).
"""

import os

RECIPE = """Brown-Butter Maple Donuts (makes 8)

Dough: 300 g bread flour, 7 g instant yeast, 50 g sugar, 5 g fine salt, 150 ml warm whole milk (40°C), 1 large egg, 40 g soft unsalted butter.
Glaze: 60 g brown butter, 120 g icing sugar, 2 tbsp maple syrup, 2 tbsp milk, pinch of salt.

1. Whisk flour, yeast, sugar and salt. Add milk and egg; knead 8 minutes until smooth and elastic, then knead in the butter for 2 minutes more.
2. Cover and rise 60 minutes until doubled in size.
3. Roll out 1.5 cm thick. Cut 8 rings with an 8 cm cutter and a 2.5 cm hole. Rest 30 minutes until puffy.
4. Fry in oil at 175°C, 60-75 seconds per side, until deep golden. Drain on a rack for 5 minutes.
5. Whisk the glaze until glossy. Dip the top of each donut and rest 10 minutes to set. Eat warm."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
