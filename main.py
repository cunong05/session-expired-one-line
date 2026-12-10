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

After writing, the program reads entry.txt back and verifies it is
exactly one line within 1-199 chars; a bad write (truncation, extra
newline, encoding slip) fails loudly instead of silently passing.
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

    # Self-check: read the file back and verify the written content is
    # exactly the intended single line. A truncated write, an extra
    # newline, or an encoding slip must fail loudly (non-zero exit)
    # instead of silently producing a bad entry for the grader.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        print(f"self-check failed: {path} content does not match entry",
              file=sys.stderr)
        return 1
    if written.count("\n") != 1 or "\r" in written:
        print(f"self-check failed: {path} is not exactly one line",
              file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 199):
        print(f"self-check failed: entry length {len(text)} outside 1-199",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars, self-check passed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
