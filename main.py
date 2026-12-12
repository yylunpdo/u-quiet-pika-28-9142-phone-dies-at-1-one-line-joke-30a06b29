#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one line (1-140 characters) to /output/entry.txt.
Pure Python standard library only; no dependencies, no network access.
"""

import os

LINE = (
    "My phone hit 1% at the till, died mid-tap, and I counted out coins "
    "while the queue watched like I was defusing a bomb."
)


def main() -> int:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
