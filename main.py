"""Save the Oversalted Soup: write the rescue plan to /output/entry.txt."""

import os

# Rescue logic, in order of impact:
# 1. Real dilution: swap a quarter of the pot for plain boiling water.
#    The salty soup that comes out is kept as stock, so nothing is wasted.
# 2. Unsalted bulk that cooks fast: small potato cubes and frozen peas
#    are tender inside ten minutes and soak up seasoned liquid as they cook.
# 3. Balance what is left: acid, a little sugar and fat blunt saltiness
#    on the tongue, and pepper plus herbs restore flavour the water thinned.
# The kettle goes on first so the water is ready the moment it is needed,
# keeping the whole rescue comfortably inside the twenty minutes.
PLAN = """1. Put the kettle on. Ladle 750 ml of soup into a jug; chill or freeze it later as stock, so nothing is wasted.
2. Add 750 ml boiling water, 200 g potato in 1 cm cubes and 150 g frozen peas. Simmer 10 minutes, until the potato is tender.
3. Taste. Stir in 2 teaspoons lemon juice or vinegar, 1 teaspoon sugar, 2 tablespoons olive oil or cream, black pepper and chopped herbs.
4. Rest 2 minutes, taste again, and serve with plain bread. Add no cheese, stock or salty garnish.
Why it works: plain water and unsalted vegetables spread the same salt through more soup, while acid and fat soften each spoonful."""


def check_limits(plan: str) -> None:
    """Fail loudly rather than ship a plan outside the bounty's caps."""
    words = len(plan.split())
    chars = len(plan) + 1  # the trailing newline written to the file
    if words > 120 or chars > 780:
        raise ValueError(f"plan over limit: {words} words, {chars} characters")


def write_entry() -> str:
    """Write the plan where the grader reads it; return the path used."""
    check_limits(PLAN)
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
