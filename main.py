#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line — the funniest line a CAPTCHA challenge could say to
a human proving they are not a robot — to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Select all squares containing a crosswalk. "
    "One of them is a painting of one, "
    "and yes, that still counts against you."
)


def main() -> None:
    # The gate refuses anything over 200 characters, so fail loudly here
    # rather than shipping an invalid entry.
    if len(LINE) > 200:
        raise ValueError(f"line is {len(LINE)} characters, over the 200 limit")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
