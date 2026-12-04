#!/usr/bin/env python3
"""The Worst Review Comment, One Line — make.fun entry.

Writes one brutal, funny, painfully honest code review comment to
/output/entry.txt. The line is aimed at the change, not the person:
it names the real fault (a bug fix that only relocated the bug)
with deadpan understatement, and every word does work.
"""

import os

LINE = "You didn't fix the bug, you just moved it somewhere with better lighting."
MAX_CHARS = 160  # the gate allows 1-160 characters


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("line is outside the 1-160 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
