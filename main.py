"""Entry for One Pan, One Perfect Omelette.

Writes one fixed omelette recipe to /output/entry.txt when that
directory exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 985 characters, inside the 1 to 1000 gate.
TEXT = """Brown Butter Mushroom and Gruyere Omelette
Serves 1, 20 cm nonstick pan.
3 eggs, 1 tbsp milk, 1/4 tsp salt, 1/8 tsp black pepper, 80 g sliced mushrooms, 15 g butter (5 g + 10 g), 30 g grated Gruyere, 1 tbsp chives, 1/2 tsp lemon zest.
1. Whisk eggs, milk, salt, pepper 20 seconds until no streaks.
2. Medium heat: cook mushrooms in 5 g butter 3 minutes until golden and dry. Remove.
3. Medium-low heat: foam 10 g butter 20 seconds.
4. Pour in eggs, stir gently 15 seconds, spread flat. Cook 60-90 seconds until edges set, centre glossy.
5. Add mushrooms, Gruyere, chives, zest to one half. Fold, rest 1 minute.
Variations: 1) 60 g chopped kimchi squeezed dry, 30 g cheddar, 1 tsp sesame seeds for mushrooms, Gruyere, zest. 2) 80 g halved cherry tomatoes, medium heat 2 minutes, 30 g mozzarella, 6 basil leaves for mushrooms, Gruyere, chives.
Tips: 1) Dry filling keeps it golden. 2) Medium-low heat keeps eggs tender. 3) Fold while glossy; carryover finishes it fluffy, never rubbery.
"""


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
