#!/usr/bin/env python3
"""Last Slice, One Line -- make.fun entry.

Competition: "Last Slice, One Line"
(slug: u-adzinsyariif-last-slice-one-line-12be72c5).

The program writes one line, in the voice of the last slice of pizza
left in the box that nobody took, of at most 140 characters, to
/output/entry.txt, the path the program/v1 harness gates on.

The line is fixed at build time: the program performs no network
access, reads no clock and uses no randomness, so every run produces
byte-identical output.
"""

import os
import sys

ENTRY = (
    "Boxed since 9 p.m., fridge light blinking like a monitor, and "
    "the man who ordered me told his date I'm 'for later' \u2014 I am "
    "the leftovers."
)

MAX_CHARS = 140


def build_entry() -> str:
    """Validate the line and return it."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def output_dir() -> str:
    """Where the entry file goes (make.fun harness or local default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    line = build_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    sys.stdout.write(f"({len(line)} chars)\n")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
