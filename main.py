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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALIBI)


if __name__ == "__main__":
    main()
