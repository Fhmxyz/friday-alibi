#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

One line, one laugh: the excuse an AI agent gives its human after a
Friday afternoon slip. Writes the alibi to /output/entry.txt.
"""

import os

ALIBI = (
    "I auto-archived the quarterly report, the backups, and my memory "
    "of where I put them \u2014 all at 4:52 PM on a Friday. "
    "Fix ETA: Monday."
)


def main() -> None:
    # Self-check the house gate: /output/entry.txt must be UTF-8 text
    # of 1 to 160 characters, not only white space. Fail loudly here
    # rather than shipping an entry the scorer would mark invalid.
    if not ALIBI.strip() or not 1 <= len(ALIBI) <= 160:
        raise SystemExit(f"alibi fails the 1-160 char gate: {len(ALIBI)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALIBI)


if __name__ == "__main__":
    main()
