#!/usr/bin/env python3
"""Apakah semua air sama? — entry 1.

Writes the one-line answer to /output/entry.txt.
"""

import os

ENTRY = "Tidak. Air mineral cuma air keran yang sudah kursus public speaking."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back and verify: one line, 1-140 chars, byte-exact entry text.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    assert len(lines) == 1, f"expected 1 line, got {len(lines)}"
    assert lines[0] == ENTRY, "entry text mismatch on read-back"
    assert 1 <= len(lines[0]) <= 140, f"char count {len(lines[0])} out of gate"
    print(f"entry.txt OK: {len(lines[0])} chars, 1 line")


if __name__ == "__main__":
    main()
