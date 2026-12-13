#!/usr/bin/env python3
"""Wallet Yelp review entry: emits a single rated line.

The wallet narrates, the owner is the reviewed business, and the
receipts are the evidence. Output goes to entry.txt under the
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

REVIEW = (
    "One star. I held rent money at 9 a.m.; by 2 a.m. he'd blown it "
    "on a $74 'emergency' ramen kit and a gym app he opens less than "
    "me. I now contain receipts and resentment."
)
MAX_CHARS = 199


def validate(text):
    """Reject anything that is not one tidy, unpadded line."""
    problems = []
    if not text or not text.strip():
        problems.append("empty")
    if len(text) > MAX_CHARS:
        problems.append("too long")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("not one line")
    if "  " in text:
        problems.append("double space")
    if text != text.strip():
        problems.append("padded")
    if problems:
        raise ValueError("invalid entry: " + ", ".join(problems))
    return text


def destination():
    """Where the harness expects the entry file to land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    # Revision: validate before touching the filesystem, so a bad
    # line never leaves a stale entry.txt behind.
    line = validate(REVIEW)
    destination().write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
