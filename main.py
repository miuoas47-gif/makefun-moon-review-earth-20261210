#!/usr/bin/env python3
"""The Moon's review of Earth, in one line.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after four billion years of watching it, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

MAX_CHARS = 140

LINE = (
    "Four billion years pulling your tides, watching your lights blink on, "
    "and the species that finally looked up asks me for Wi-Fi."
)


def validate(line: str) -> None:
    """Enforce the competition's gate: one line, English, <= 140 chars."""
    if not line:
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("line must not contain a link")
    line.encode("ascii")  # English only: plain ASCII


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
