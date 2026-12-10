#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one funny line about the moment a phone dies at 1% battery
to /output/entry.txt. The line is a fixed string: the joke is the text
itself, and the program's only job is to deliver it byte-exact.
"""

import os

LINE = "My phone hit 1% and died mid-'I love you', so now she thinks I only lov her."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition gate before writing: 1-140 chars, one line,
    not only whitespace. Fail loudly rather than submit an invalid entry."""
    if not line or line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-blank line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-140")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
