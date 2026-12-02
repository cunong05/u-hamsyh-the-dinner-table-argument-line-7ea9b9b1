#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty
u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = "A steak that needs sauce already failed; the sauce is just its apology letter."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
