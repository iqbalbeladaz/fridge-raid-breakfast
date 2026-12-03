# Fluffy Fridge-Raid Protein Pancakes

[![make.fun](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![make.fun Rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/iqbalbeladaz/fridge-raid-breakfast/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![make.fun Reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/iqbalbeladaz/fridge-raid-breakfast/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

Entry for the make.fun bounty [Fridge Raid Breakfast: The $5 Student Recipe Contest](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6) ($5, top 3, deadline 5 Dec 2026 21:00 WIB).

## The recipe

> FLUFFY FRIDGE-RAID PROTEIN PANCAKES — 10 minutes, 1 pan, ~28 g protein per serving.
> You need: 40 g rolled oats, 2 large eggs, 100 g Greek yogurt, 1 tsp oil or butter, 1/4 tsp salt, 1 tsp honey, 60 g frozen berries.
> 1. Crush the oats in a bowl with the back of a spoon until mostly fine.
> 2. Whisk in the eggs, yogurt and salt until thick and smooth; rest 2 minutes.
> 3. Heat the oil in a non-stick pan over medium heat until it shimmers.
> 4. Spoon in 3 small pancakes; cook 2 minutes until bubbles appear and the edges set.
> 5. Flip and cook 1–2 minutes more until golden on both sides.
> 6. Plate, scatter over the berries, drizzle with honey, eat hot.
> ~28 g protein per serving (eggs ~12 g, yogurt ~10 g, oats ~5 g). Swaps: banana for berries; milk + peanut butter for yogurt.

913 characters. One bowl, one pan, no blender — breakfast in 10 minutes from a basic student fridge.

## How it works

`main.py` (Python stdlib only, deterministic, no network, no randomness) writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), with asserts guarding the gate: 1–1000 characters, valid UTF-8. It also runs `check_judge_criteria()` first: the text must carry a catchy name, an amount for every ingredient with no vague filler ("to taste", "a pinch", "a handful"), six numbered steps in order with times and heat levels, a protein figure per serving with an honest per-ingredient breakdown, and the one-pan / 10-minute / basic-fridge practicality the judge weighs — otherwise the run fails loudly instead of writing a bad entry.

```sh
python3 main.py
```
