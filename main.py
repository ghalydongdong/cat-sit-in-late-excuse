#!/usr/bin/env python3
"""One-line excuse for being late you'd actually send (<=140 chars)."""
import os

ENTRY = (
    "Running ten minutes behind — my cat staged a sit-in on my "
    "only clean shirt, and negotiations ran longer than expected."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
