#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest — make.fun entry.

Writes one complete 10-minute, high-protein breakfast recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, no network. Deterministic: two runs
produce byte-identical output.
"""

import os
import sys

RECIPE = """FLUFFY FRIDGE-RAID PROTEIN PANCAKES
10 minutes · 1 pan · ~28 g protein per serving

You need: 40 g rolled oats, 2 large eggs, 100 g Greek yogurt, 1 tsp oil or butter, 1/4 tsp salt, 1 tsp honey, 60 g frozen berries.

1. Tip the oats into a bowl and crush them with the back of a spoon until mostly fine.
2. Crack in the eggs, add the yogurt and salt, and whisk until thick and smooth. Rest 2 minutes so the oats soften.
3. Heat the oil in a non-stick pan over medium heat until it shimmers.
4. Spoon in 3 small pancakes. Cook 2 minutes, until bubbles appear and the edges set.
5. Flip and cook 1-2 minutes more until golden on both sides.
6. Slide onto a plate, scatter over the berries, drizzle with honey, and eat hot.

~28 g protein per serving: eggs ~12 g, yogurt ~10 g, oats ~5 g. Swap: no berries, use half a sliced banana; no yogurt, use 100 ml milk plus 1 tbsp peanut butter. One bowl, one pan, no blender."""

# The judge's gate: /output/entry.txt must be UTF-8 text of 1-1000 chars.
MAX_CHARS = 1000


def check_judge_criteria(text: str) -> None:
    """Fail loudly instead of writing an entry that cannot win."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    lowered = text.lower()
    # Catchy name on the first line.
    if "pancakes" not in text.splitlines()[0].lower():
        raise SystemExit("first line must carry the catchy recipe name")
    # Every ingredient carries an amount; no vague filler.
    for vague in ("to taste", "a pinch", "some ", "a handful", "a little"):
        if vague in lowered:
            raise SystemExit(f"vague amount found: {vague!r}")
    # Numbered steps in order, 1..6.
    steps = [line for line in text.splitlines()
             if line and line[0].isdigit() and line[1] == "."]
    if [int(s.split(".")[0]) for s in steps] != [1, 2, 3, 4, 5, 6]:
        raise SystemExit("steps must be numbered 1-6 in order")
    # Protein figure per serving, with an honest per-ingredient breakdown.
    if "protein per serving" not in lowered or "eggs ~12 g" not in text:
        raise SystemExit("protein per serving with breakdown is required")
    # Practicality: one pan, ten minutes, basic-fridge ingredients only.
    for must in ("1 pan", "10 minutes", "rolled oats", "eggs",
                 "greek yogurt", "frozen berries"):
        if must.lower() not in lowered:
            raise SystemExit(f"missing required element: {must}")
    # Times and heat in the steps, so a tired student can follow them.
    if "2 minutes" not in text or "medium heat" not in lowered:
        raise SystemExit("steps must carry times and heat level")
    # The headline protein figure must be honest: the per-ingredient
    # breakdown (eggs ~12 g, yogurt ~10 g, oats ~5 g) must sum to within
    # 2 g of the "~28 g" headline, so the figure is a real estimate.
    import re
    header = text.splitlines()[1]
    headline = int(re.search(r"~(\d+) g", header).group(1))
    last_line = text.splitlines()[-1]
    breakdown = last_line.split(":", 1)[1]
    parts = [int(n) for n in re.findall(r"~(\d+) g", breakdown)]
    if abs(sum(parts) - headline) > 2:
        raise SystemExit(
            f"protein breakdown {parts} sums to {sum(parts)} g, "
            f"headline says ~{headline} g")


def main() -> None:
    check_judge_criteria(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    # Round-trip: what the grader reads back must be byte-identical.
    with open(path, encoding="utf-8") as fh:
        if fh.read() != RECIPE:
            raise SystemExit("entry.txt round-trip mismatch")
    print(f"wrote {path} ({len(RECIPE)} chars, "
          f"{len(RECIPE.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
