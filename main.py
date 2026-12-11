#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one line to /output/entry.txt (1-200 chars, UTF-8): an excuse for
being late that lands as a joke. Stdlib only.

The moment: the front door, mid-exit, when the smart lock decides to
update its firmware right then, reclassifies its owner as a stranger,
and keeps him inside with the shopping bags while the meeting starts
without him. The joke is the lock's confidence, not the traffic.
"""

import os

ENTRY = (
    "My smart lock updated itself mid-exit, decided I was an intruder, "
    "and locked me in with my own groceries for twenty minutes."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
