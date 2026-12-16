"""Save the Oversalted Soup: one rescue plan, at most 120 words.

Red lentils rebuild body after the salty broth is swapped for
hot water; the saved broth seasons a later pot instead.
"""

import os

ENTRY = """1. Remove 1 litre broth to a jar for later cooking. 2. Add 1 litre hot water, 150 g red lentils, 1 teaspoon turmeric or cumin. 3. Simmer 15 minutes, stirring twice; lentils will dissolve. 4. Add 1 tablespoon lemon juice. 5. Taste before adding any broth back.
Why: lentils thicken the diluted soup so it tastes like soup, not salty water."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
