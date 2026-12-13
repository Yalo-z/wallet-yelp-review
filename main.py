#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line (at most 199 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when that variable is not set.
"""

import os
from pathlib import Path

# Voice check: wallet as reviewer, star-rating energy, concrete 2 a.m. spend.
LINE = "One star. I held rent money at 9 a.m.; by 2 a.m. he'd blown it on a $74 'emergency' ramen kit and a gym app he opens less than me. I now contain receipts and resentment."


def check(line: str) -> str:
    """Guard the entry: one unpadded line of 1-199 characters."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if line != line.strip() or not line.strip():
        raise ValueError("entry must be unpadded and not only whitespace")
    return line


def main() -> None:
    line = check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
