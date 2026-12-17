"""Cold brew concentrate formula in one short recipe.

150 g of breadcrumb-coarse coffee to 1000 g of cold filtered water
is a 1:6.7 concentrate; diluted 1:1 it lands at a full 1:13.3 in
the cup. Sixteen hours in the fridge extracts sweetness without
the woody bitterness of a longer steep, filtering without squeezing
keeps bitter fines out, and 1 g of salt quietly suppresses the
bitterness that remains.
"""

import os

LINE = (
    "Stir 150g breadcrumb-coarse coffee + 1000g cold filtered "
    "water in a jar; steep 16h in fridge, filter—never squeeze—"
    "dilute 1:1 cold water. Secret: 1g salt cancels bitterness."
)


def main():
    # Competition gate: one recipe, at most 180 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
