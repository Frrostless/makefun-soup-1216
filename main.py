"""Save the Oversalted Soup: one rescue plan, at most 120 words.

Half the pot is rebuilt unsalted, then the salty half seasons
it back by degrees, tasting as you go.
"""

import os

ENTRY = """1. Scoop out 1.5 litres soup into a bowl; refrigerate it for tomorrow. 2. To the pot add 1 litre hot water, 200 g frozen peas or mixed vegetables, 1 diced onion. 3. Boil, then simmer 10 minutes. 4. Blend one-third for body, 30 seconds. 5. Taste; stir back reserved soup 200 ml at a time until balanced.
Why: you rebuild half the pot unsalted, then season it precisely with the salty half."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
