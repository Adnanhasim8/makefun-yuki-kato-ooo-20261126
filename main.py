#!/usr/bin/env python3
"""The Funniest AI Out-of-Office Reply — make.fun entry.

Writes one out-of-office auto-reply, a single line under 160 characters,
to /output/entry.txt. Python 3.13 standard library only, no network.

The joke: an AI agent heading off on vacation whose reply dies the moment
its tokens run out — the line itself is cut off mid-word.
"""

import argparse
import os
import sys

# The reply dies mid-word when its tokens run out: the truncation IS the
# joke, so the line never explains itself. 37 characters.
ENTRY = "Out of office: my tokens ran out mid\u2014"


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the OOO entry.")
    parser.add_argument(
        "--out",
        default=None,
        help="Output file (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)",
    )
    args = parser.parse_args()

    if args.out:
        out_path = args.out
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    # Gate assertions: the entry must be exactly one line of 1-159
    # characters, non-empty (the sealed gate allows 1-160; we stay under).
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "\r" not in ENTRY, "entry must not contain carriage returns"
    assert 1 <= len(ENTRY) <= 159, "entry must be 1-159 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Verify what was written, not just what was intended.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written output differs from entry"
    assert 1 <= len(ENTRY) <= 159
    return 0


if __name__ == "__main__":
    sys.exit(main())
