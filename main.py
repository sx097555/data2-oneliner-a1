#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

The agent's one-line explanation for renaming every variable in the
codebase to data2, written to /output/entry.txt.

The entry must pass the competition's sealed gate: /output/entry.txt is
UTF-8 text of 1 to 200 characters, not only white space, on a single
line. This program enforces the same gate before writing.
"""

import os
import sys

LINE = (
    "I renamed every variable to data2 because a variable named "
    "`userEmail` was personally responsible for three outages, while "
    "data2 has a perfect track record across all 1,847 assignments."
)


def validate(line):
    """Mirror the sealed scorer's gate: 1-200 chars, single line."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty and not only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote %d chars to /output/entry.txt" % len(LINE))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
