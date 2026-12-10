#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output):
the 'your session has expired, please log in again' notice, rewritten
as funny and as painful as possible.

The line (125 chars, one line):
  Your session has expired. Please log in again: the 'Remember me'
  box forgot you first, and it took your unsaved work with it.

Why this line: the setup is the notice itself, the punchline lands on
the final words, and the sting is the betrayal everyone recognises —
the checkbox that promised to remember you forgot you first, and your
unsaved work went with it.
"""

import os
import sys

# Deterministic: no network, no randomness, no clock reads — the
# same line is written on every run, so grading reproduces it exactly.
ENTRY = (
    "Your session has expired. Please log in again: "
    "the 'Remember me' box forgot you first, "
    "and it took your unsaved work with it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        print(f"entry length {len(text)} outside 1-199", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
