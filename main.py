"""Save the Oversalted Soup: one rescue plan, at most 120 words.

Final-window version: double the pot, halve the salt, freeze the extra half.
"""

import os

ENTRY = """Double the pot, halve the salt, 15 minutes: 1. Pour soup into your biggest pot; add equal volume hot water (1 litre soup + 1 litre water). 2. Add 400g frozen peas or diced potato, 1 tbsp olive oil, juice of half a lemon. 3. Simmer 10 minutes until potato is tender. 4. Taste: salt should read seasoned, not sharp; add lemon, never sugar, if still harsh. 5. Freeze the extra half labelled 'free soup'. Check: second spoon tastes like soup, not seawater. Why: dilution is the only fix that actually removes salt per spoon."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
