"""Save the Oversalted Soup: one rescue plan, at most 120 words.

Dilution happens twice: once in the pot, once in each bowl over
plain rice or couscous with yogurt on top.
"""

import os

ENTRY = """1. Swap 600 ml broth for 600 ml hot water; save broth. 2. Simmer 5 minutes; add lemon 2 teaspoons. 3. Put 1/2 cup cooked plain rice or couscous in each bowl. 4. Ladle soup over; top with 1 tablespoon yogurt and herbs. 5. Serve unsalted bread; no salt on table.
Why: pot dilution plus unsalted bulk in the bowl cuts salt twice without throwing food away."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
