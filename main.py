#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You -- make.fun entry.

Writes the plant's one-line performance review of its caretaker to
/output/entry.txt. Standard library only; no network access, no files read.
"""

import os

LINE = (
    "I asked for indirect light and a drink on Sundays. "
    "I got a north-facing shelf and a monsoon every third Tuesday. "
    "Still alive. Still disappointed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(LINE)}")
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
