#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun entry.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt: exact amounts, kneading/proofing/frying with times
and temperatures, two topping variations, and three fail-proof tips.

Deterministic: every run writes the same bytes. Standard library only.
The output path is absolute, so the program never depends on the
current working directory.
"""

RECIPE_LINES = [
    "High-Protein Donuts (1 kg flour)",
    "Mix 1000g high-protein flour, 15g instant yeast, 120g sugar, 12g salt.",
    "Add 2 eggs, 450ml warm milk, 80g soft butter. Knead 10 min until smooth.",
    "Proof 60 min until doubled. Roll 1.5cm thick, cut 8cm rings, proof 30 min.",
    "Fry at 175C, 90 sec per side, until golden. Drain on a rack.",
    "Topping 1, vanilla glaze: 200g icing sugar, 3 tbsp milk, 1 tsp vanilla.",
    "Topping 2, cinnamon sugar: 100g sugar, 2 tsp cinnamon, toss while warm.",
    "Tip 1: hold oil at 175C — cooler fries greasy, hotter stays raw inside.",
    "Tip 2: fry 3-4 at a time; crowding drops the oil temperature.",
    "Tip 3: eat the same day; reheat 10 sec in the microwave to soften.",
]

OUTPUT = "/output/entry.txt"
LIMIT = 1000


def main() -> None:
    recipe = "\n".join(RECIPE_LINES)
    assert 1 <= len(recipe) <= LIMIT, f"recipe is {len(recipe)} chars"
    with open(OUTPUT, "w", encoding="utf-8") as handle:
        handle.write(recipe + "\n")
    # Read back: ship exactly the recipe we reviewed, nothing else.
    if open(OUTPUT, encoding="utf-8").read() != recipe + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(recipe)


if __name__ == "__main__":
    main()
