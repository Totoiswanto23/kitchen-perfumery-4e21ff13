#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes one DIY inspired-by perfume recipe (980 characters) to
/output/entry.txt, or to a path given as argv[1] for local testing.
Python standard library only.
"""

import os
import sys

ENTRY = """Good Girl, Inspired: Kitchen Perfumery (50 g, 20% concentrate)
Almond-coffee opening, white-floral heart, warm sweet base. Use skin-safe fragrance oils/absolutes; obey supplier/IFRA limits.
TOP: almond 1.00 g, coffee 0.80 g
HEART: tuberose 2.20 g, jasmine sambac 2.00 g
BASE: tonka bean 1.60 g, cacao 0.90 g, vanilla 1.50 g
Carrier: perfumer's alcohol 40.00 g (total 50.00 g)
1) Weigh on a 0.01 g scale into a clean glass beaker: base first, then heart, then top. Stir gently 1 minute; rest 10 minutes.
2) Add alcohol slowly, stirring. Funnel into a dark glass spray bottle; label name/date. Keep away from flame/heat; ventilate, wear gloves.
3) Macerate/cure 2-4 weeks in a cool, dark cupboard. Shake daily in week 1, then weekly. Test on a paper strip before wearing.
Safety: never apply undiluted oils to skin. Patch test: 1 spray on inner elbow, wait 24-48 hours; stop and wash off if redness, itching or burning. External use only; avoid eyes, broken skin, children and pets."""


REQUIRED_NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
)


def validate(entry):
    """Fail hard if the recipe breaks the bounty text rules."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(
            f"entry must be 1-1000 characters, got {len(entry)}"
        )
    lowered = entry.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"entry is missing required notes: {missing}")


def main():
    validate(ENTRY)
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
