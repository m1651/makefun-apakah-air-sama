#!/usr/bin/env python3
"""Entry for make.fun competition u-coral-stork-91-apakah-semua-air-sama-09b3382a.

Writes one Indonesian one-liner answering "Apakah semua air sama?" to
/output/entry.txt (falling back to a local output/entry.txt when /output
is not writable). Gate: UTF-8 text of 1 to 140 characters, not only
whitespace, on a single line.
"""

import os
import sys

ENTRY = (
    "Tidak\u2014air hujan gratis, air botol dijual sepuluh ribu; "
    "yang beda bukan airnya, tapi keberanian penjualnya."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    # Gate checks from competition.yaml: 1-140 chars, not only whitespace,
    # single line.
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, outside the 1-140 gate"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"

    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            written = path
            break
        except OSError:
            continue
    if written is None:
        print("error: could not write entry.txt anywhere", file=sys.stderr)
        sys.exit(1)

    print(text)
    print(f"[{len(text)} chars, {len(text.encode('utf-8'))} bytes -> {written}]")


if __name__ == "__main__":
    main()
