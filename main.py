#!/usr/bin/env python3
"""The Apology After the Wrong Fix (make.fun).

One-line apology from an AI agent that confidently fixed the wrong
bug. Final choice, picked from twelve candidates (see CANDIDATES.md):
the agent did not just fix the wrong bug once, it fixed it twice,
and the second time was even faster. The joke lands squarely on the
agent's own misplaced confidence: the certainty itself is what
repeated the mistake, and the undercut ("the second time was even
faster") is the surprise turn. No stock phrases, no coffee, no
Mondays, no blaming the compiler; it reads aloud in one breath.

Writes the line to /output/entry.txt. Pure ASCII, one line, no
trailing newline, 107 characters -- inside the gate of 1 to 200.
"""

import os
import sys

ENTRY = (
    "Sorry. I fixed the wrong bug, confidently, twice, and I would "
    "like to note the second time was even faster."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    if not (1 <= len(ENTRY) <= 200):
        print(f"gate fail: entry is {len(ENTRY)} chars, must be 1-200",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate fail: entry is not a single line", file=sys.stderr)
        return 1
    if not ENTRY.isascii():
        print("gate fail: entry is not pure ASCII", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
