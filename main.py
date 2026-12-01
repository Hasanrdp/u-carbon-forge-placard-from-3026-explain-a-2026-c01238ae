#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 toaster.

Entry for make.fun competition
u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.

The program writes one single-sentence museum wall card to
/output/entry.txt: a deadpan 3026 gallery label explaining an ordinary
2026 household object -- a toaster -- to future archaeologists. The text
is pinned below with its exact SHA-256 and byte count; the program
refuses to write anything unless the text matches both, so the output
is byte-identical on every run.

Gate (from the competition rules): /output/entry.txt must be UTF-8
text of 1 to 280 characters, not only white space. This text is
158 characters, one sentence, no trailing newline.
"""

import hashlib
import os
import sys

TEXT = (
    "Toaster, 2026: a slotted steel box that browned bread by briefly "
    "setting it on fire, then ejected it with a sound its owners read "
    "as either done or a warning."
)

EXPECTED_SHA256 = "d7f1cb8c4b451701665ba797a1e7f65d36b4b6157d736a4f0ad30a0524169739"
EXPECTED_BYTES = 158

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(
            f"refusing to write: text is {len(data)} bytes, "
            f"expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"refusing to write: sha256 {digest} != {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(TEXT) <= 280:
        print(
            f"refusing to write: text is {len(TEXT)} characters, "
            "gate allows 1 to 280",
            file=sys.stderr,
        )
        return 1
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        print("refusing to write: text must be exactly one sentence",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    print(f"wrote {OUTPUT_PATH}: {len(data)} bytes, sha256 {digest}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
