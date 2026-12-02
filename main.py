#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer for make.fun bounty
u-coral-stork-91-apakah-semua-air-sama-09b3382a.

Writes the entry line to /output/entry.txt (or $ENTRY_OUTPUT when set,
so it can be verified locally without a sandbox).
"""

import os
import sys

# FINAL: same three-beat escalation (gratis -> lima ribu -> priceless),
# but the ending is now grammatically clean and punchier --
# "rindu tak berbalas" (unrequited longing) instead of the awkward
# "rindu yang tak pulang" (longing itself cannot "come home").
ENTRY = (
    "Tidak: H\u2082O-nya sama, nasibnya beda \u2014 air hujan gratis, "
    "air mineral lima ribu, air matamu asin karena rindu tak berbalas."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
