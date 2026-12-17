"""Cold brew concentrate formula in one short recipe.

125 g of breadcrumb-coarse coffee to 1000 g of cold filtered water
is a 1:8 concentrate; diluted 1:1 it lands at a balanced 1:16 in
the cup. Sixteen hours in the fridge extracts sweetness without
the woody bitterness of a longer steep, filtering without squeezing
keeps bitter fines out, and 1 g of salt quietly suppresses the
bitterness that remains.
"""

import os

LINE = (
    "125g breadcrumb-coarse coffee + 1000g cold filtered water; "
    "steep 16h fridge, filter without squeezing, dilute 1:1 cold "
    "water. Secret: 1g salt in the jar cancels bitterness."
)


def main():
    # Competition gate: one recipe, at most 180 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
