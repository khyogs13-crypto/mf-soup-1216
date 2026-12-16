"""Save the Oversalted Soup: write the rescue plan to /output/entry.txt."""

import os

# One practical plan, at most 120 words: dilute, add unsalted bulk that
# cooks inside twenty minutes, then balance the remaining saltiness.
# Nothing is thrown away -- the ladled-out soup becomes tomorrow's stock.
PLAN = """1. Ladle 500 ml of soup into a jug and freeze it for stock; nothing is wasted.
2. Stir 750 ml hot water and 150 g rinsed white rice into the pot. Simmer gently for 12 minutes, stirring twice, until the rice is tender.
3. Taste. Stir in 1 teaspoon lemon juice, 1 teaspoon sugar, 2 tablespoons cream or olive oil, black pepper, and chopped parsley.
4. Rest 2 minutes, taste again, and serve over unsalted rice or with plain bread; add no salty garnish.
Why it works: extra water and unsalted rice spread the same salt through more food, while acid and fat soften how salty each spoonful tastes."""


def write_entry() -> str:
    """Write the plan where the grader reads it; return the path used."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(PLAN + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


if __name__ == "__main__":
    print(write_entry())
