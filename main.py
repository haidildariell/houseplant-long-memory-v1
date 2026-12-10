#!/usr/bin/env python3
"""The Houseplant's Long Memory — entry for make.fun.

Writes one line of text to /output/entry.txt.
Standard library only. Deterministic, no network access.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = "The soil cracked weeks ago, but I didn't want to interrupt whatever you've been so busy doing."


def resolve_output_path():
    """Return the absolute path of the entry file."""
    return os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(path, line):
    """Write one line plus a single trailing newline, UTF-8."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    write_entry(resolve_output_path(), LINE)


if __name__ == "__main__":
    main()
