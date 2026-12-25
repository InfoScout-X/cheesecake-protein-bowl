"""One Bowl, Five Minutes: Best High-Protein Snack.

Gate: /output/entry.txt, UTF-8, 1-180 characters.
"""

import os

ENTRY = 'Whisk 200g Greek yogurt + 1 scoop whey thick, fold in 100g cottage cheese, top with microwaved berries, 1 tbsp peanut butter, cinnamon. 5 min, ~55g protein, cheesecake energy.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Exact amounts, one bowl, no cooking beyond warming berries; protein math is plausible (~20+25+11g).
