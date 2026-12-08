#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - one line of GPS dialogue.

Writes the joke to /output/entry.txt (UTF-8, 1-200 chars).
"""

import os

ENTRY = "In 500 metres, turn around, go home, and tell everyone you meant to come here."

def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    text += "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text.strip())} chars)")

if __name__ == "__main__":
    main()
