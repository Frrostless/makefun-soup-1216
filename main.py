"""Save the Oversalted Soup: one rescue plan, at most 120 words.

Orthogonal rewrite after R1: keep every vegetable, rinse off the
salty coating and replace the broth instead of removing half the pot.
"""

import os

ENTRY = """Serve-ready in 12 minutes: keep every vegetable, replace the salty broth. 1. Strain the whole pot through a colander over a jug; keep the vegetables exactly as they are. 2. Rinse vegetables 20 seconds under warm water, shaking twice. 3. Return them to the pot with 1.5 litres hot water, 1 tablespoon olive oil, 1 teaspoon lemon juice. 4. Simmer 8 minutes; taste once. 5. If flat, stir back salty broth 100 ml at a time, maximum 300 ml. Salt falls roughly 70%. Check: first spoon tastes seasoned, never salty.
Why: most salt sits in the broth, so rinsed vegetables in fresh liquid reset the pot fast."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
