"""Save the Oversalted Soup: one rescue plan, at most 120 words.

Dilution first, then yogurt, lemon and herbs rebalance what
salt remains, so it tastes bright rather than harsh.
"""

import os

ENTRY = """1. Dilute first: swap 1 litre broth for 1 litre hot water, saving the broth. 2. Simmer 5 minutes with 1 bay leaf or herb sprigs. 3. Whisk 150 g yogurt with a ladle of hot soup, stir back off the boil. 4. Add lemon zest and 2 teaspoons juice. 5. Taste and serve immediately.
Why: yogurt's tang and fat blunt salt perception after dilution has done the measurable work."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
