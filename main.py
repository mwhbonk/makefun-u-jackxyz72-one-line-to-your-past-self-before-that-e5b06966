#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line -- a warning to my past self, moments before
the trade -- to /output/entry.txt. Deterministic: no network, no clock,
no randomness, no input files.
"""

import os

LINE = "Past me, don't open that 50x long on the dog coin at 3 a.m. — in twenty minutes it's down 90% and you're the exit liquidity."


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
