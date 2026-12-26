"""make.fun entry: one-line recipe for the perfect bowl of ramen.

The trick is keeping the miso off the heat: boiling miso dulls its aroma,
so it is stirred into hot dashi only after the pot leaves the burner.
Noodles are cooked separately so their starch does not cloud the broth.
Running this file validates the entry and writes it to /output/entry.txt.
"""

import os

ENTRY = "Simmer 500ml dashi with 3 ginger slices 3 min; cook 90g ramen 2 min separately and boil an egg 6½ min; off heat, stir in 2 tbsp miso, then add noodles, egg, 80g chashu, scallions and nori."


def validate(entry=ENTRY):
    assert entry, "entry must be non-empty"
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must be stripped"
    assert 1 <= len(entry) <= 200, "entry must be 1-200 chars"
    assert entry[0].isalpha(), "entry must start with a letter"
    assert entry[-1] in ".!?", "entry must end with . ! or ?"
    for phrase in ("500ml dashi", "90g ramen", "6½ min", "off heat", "2 tbsp miso"):
        assert phrase in entry, f"entry must contain {phrase!r}"
    return entry


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
