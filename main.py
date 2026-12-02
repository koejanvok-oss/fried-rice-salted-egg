#!/usr/bin/env python3
"""Salted-egg char siu fried rice — make.fun entry.

Writes the recipe to /output/entry.txt when run.
"""

import os

RECIPE = (
    "SALTED-EGG CHAR SIU FRIED RICE. 2 bowls cold day-old rice. "
    "Sauce: 1 tbsp light soy, 1 tbsp oyster sauce, 1 tsp dark soy, "
    "1 tsp sesame oil, pinch sugar. 150g char siu, diced. "
    "1 salted duck egg yolk, mashed. 80g frozen peas, 2 spring onions. "
    "2 eggs, beaten. 3 garlic cloves, 1 tsp grated ginger, "
    "1 tbsp crispy shallots. "
    "1) Wok highest heat 1 min, 1 tbsp oil till smoking. "
    "2) Char siu 1 min till edges crisp. "
    "3) Garlic, ginger 20 sec. "
    "4) Egg in, scramble 20 sec. "
    "5) Rice in, fry 2 min, pressing down. "
    "6) Sauces round the edge, toss 1 min. "
    "7) Yolk mashed through till every grain glistens gold, peas, greens, "
    "shallots, 30 sec. "
    "Variations: swap char siu for lap cheong sausage; make it vegetarian "
    "with smoked tofu and extra yolk. "
    "Tips: cold day-old rice only, fresh rice turns to mush; yolk goes in "
    "last so it coats, not scrambles; wok hottest before oil for smoky wok "
    "hei, and never crowd the pan or the rice steams."
)


def main():
    # No trailing newline: the entry must be exactly the 912-char recipe.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
