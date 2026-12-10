#!/usr/bin/env python3
"""Revised writer for the 'Your Mom's Most Repeated Line' entry.

Outputs the mother's line to /output/entry.txt and then validates
the written file: content must round-trip exactly and the length
must satisfy the <=200 character gate (56 chars for this line).
"""

import os
import sys

FILE_PATH = "/output/entry.txt"
LINE_LENGTH = 56
MAX_ALLOWED = 200

MOM_LINE = "Jangan jajan di luar, nasinya di magic com masih banyak."


def save_line(path: str, line: str) -> None:
    head = os.path.dirname(path)
    if head:
        os.makedirs(head, exist_ok=True)
    stream = open(path, "w", encoding="utf-8", newline="")
    try:
        stream.write(line)
    finally:
        stream.close()


def validate(path: str, line: str) -> None:
    with open(path, "r", encoding="utf-8", newline="") as stream:
        reread = stream.read()
    if reread != line:
        raise AssertionError("written file does not equal the mom line")
    assert len(reread) == LINE_LENGTH, (
        f"expected {LINE_LENGTH} chars, got {len(reread)}"
    )
    assert len(reread) <= MAX_ALLOWED, "line exceeds 200 char limit"
    if len(reread) != 56:
        raise ValueError("line must be exactly 56 characters")
    if "\n" in reread or reread.endswith("\n"):
        raise ValueError("line must be single-line with no trailing newline")


def entrypoint() -> int:
    save_line(FILE_PATH, MOM_LINE)
    validate(FILE_PATH, MOM_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(entrypoint())
