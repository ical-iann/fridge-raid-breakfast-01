#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe.

Writes one complete recipe to /output/entry.txt (1-1000 chars, UTF-8).
Deterministic: no network, no randomness, no clock reads.
"""
import os

RECIPE = """Golden Fiesta Toast: Cheesy Eggs & Smoky Beans -- ~30g protein, ~$1.50, 10 minutes, one pan.

Ingredients (1 serving):
- 2 eggs
- 2 slices bread
- 1/2 cup canned black beans, drained
- 1/4 cup grated cheese
- 1 handful frozen spinach
- 1 tsp butter or oil, 1/2 tsp smoked paprika, hot sauce, salt & pepper

Steps:
1. Melt butter in a pan over medium heat; fry the spinach 1 minute until wilted.
2. Add beans, paprika, salt and hot sauce; mash lightly so they turn smoky and saucy.
3. Push beans aside, crack in the eggs; scramble gently 2 minutes until soft and glossy.
4. Fold in the cheese until melted and gooey, then pile everything onto the toast.
5. Butter and crisp the bread in the same pan first if you like crunch; finish with hot sauce.

Protein: ~30g per serving (eggs 12g, beans 7g, cheese 7g, bread 4g). No beans? Swap in chickpeas or baked beans.
"""

def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
