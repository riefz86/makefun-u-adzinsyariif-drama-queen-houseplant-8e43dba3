#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic line, in the voice of a neglected houseplant,
to /output/entry.txt (UTF-8, single line, 137 characters).
"""
import os

LINE = "Day 41 without water. I'm drinking my own condensation, and when I die I'm haunting the Wi-Fi router — the only thing that ever gets fed."

def main():
    # Gate: the entry must be 1-140 characters, one line, UTF-8.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
