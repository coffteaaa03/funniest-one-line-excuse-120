#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (make.fun entry).

Writes one funny excuse for being late to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "The pharmacy gave me the wrong tablets, so I spent the morning convincing a very patient pharmacist I had never met her."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (1 line, 1-120 chars):
    # a silent invalid write would fail grading with no clue why.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be one line of 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
