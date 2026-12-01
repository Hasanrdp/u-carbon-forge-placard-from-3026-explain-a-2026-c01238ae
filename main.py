#!/usr/bin/env python3
"""Placard from 3026: explain a 2026 object.

Writes the placard text for the make.fun bounty
u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.
"""

import os

TEXT = (
    "Toaster, 2026: a slotted steel box that browned bread by "
    "briefly setting it on fire, then ejected it with a sound its "
    "owners read as either done or a warning."
)

OUTPUT = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


def check_output() -> bool:
    """Return True when the written file matches the placard exactly."""
    with open(OUTPUT, "rb") as fh:
        data = fh.read()
    return data == TEXT.encode("utf-8")


# The placard is exactly 158 bytes, no trailing newline.

if __name__ == "__main__":
    main()
