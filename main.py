"""Save the Oversalted Soup: one rescue plan, at most 120 words.

The plan swaps part of the salty broth for unsalted liquid and
bulk, saves the broth as seasoning, and ends with one line on
why the fix works. Nothing is poured away.
"""

import os

ENTRY = """1. Ladle 1 litre of broth (not vegetables) into a jug; freeze it later as salty stock. 2. Add 1 litre hot water, 1 chopped carrot and 1 diced potato to the pot. 3. Simmer 12 minutes, until potato is tender. 4. Taste; add back salty broth 100 ml at a time only if needed. 5. Finish with 1 teaspoon lemon juice and black pepper; serve.
Why: swapping a third of the broth for unsalted liquid cuts salt about a third, and nothing is wasted."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
