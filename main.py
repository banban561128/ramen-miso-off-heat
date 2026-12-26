"""make.fun entry: one-line recipe for the perfect bowl of ramen.

Two small techniques carry the whole bowl:

1. Off-heat miso. Miso is a living, aromatic paste; boiling it dulls
   its fragrance and flattens the fermented depth. So the dashi is
   simmered first (with ginger for warmth), taken off the burner,
   and only then is the miso stirred in. The residual heat is more
   than enough to dissolve it while keeping its aroma intact.

2. Noodles cooked separately. Ramen releases starch as it cooks.
   Boiling the noodles in their own water keeps that starch out of
   the soup, so the miso broth stays clear, glossy, and clean-tasting
   instead of turning cloudy and gummy.

The egg (6½ min for a jammy yolk) and the toppings -- chashu,
scallions, nori -- are added at the end, once the broth is seasoned,
so nothing overcooks while the soup is being finished.

Running this file validates the entry (single line, 1-200 chars,
required quantities present) and writes it to /output/entry.txt,
then reads it back to confirm the write landed exactly.
"""

import os

# The one-line entry. Quantities are load-bearing: 500ml dashi for a
# single generous bowl, 90g ramen as a standard portion, 6½ min for a
# jammy egg, and 2 tbsp miso added off heat so it never boils.
ENTRY = "Simmer 500ml dashi with 3 ginger slices 3 min; cook 90g ramen 2 min separately and boil an egg 6½ min; off heat, stir in 2 tbsp miso, then add noodles, egg, 80g chashu, scallions and nori."


def validate(entry=ENTRY):
    # Structural checks: the contest wants exactly one clean line.
    assert entry, "entry must be non-empty"
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must be stripped"
    assert 1 <= len(entry) <= 200, "entry must be 1-200 chars"
    assert entry[0].isalpha(), "entry must start with a letter"
    assert entry[-1] in ".!?", "entry must end with . ! or ?"
    # Three clauses (broth; noodles+egg; assembly) joined by two semicolons.
    assert entry.count(";") == 2, "entry must have exactly two semicolons"
    # Content checks: the key quantities and the off-heat step must
    # survive any future edit, since they are the point of the recipe.
    for phrase in ("500ml dashi", "90g ramen", "6½ min", "off heat", "2 tbsp miso"):
        assert phrase in entry, f"entry must contain {phrase!r}"
    return entry


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and assert, so a truncated or mangled write fails loudly.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
