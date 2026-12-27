#!/usr/bin/env python3
"""Cancelled in Morse Code — one-liner: typing dots, then nothing.

The second plate goes back in the cupboard: dinner for two,
cancelled in Morse code. Punchline lands on the final word.
"""

import os

ENTRY = (
    "She typed, stopped, and I put the second plate back in the "
    "cupboard—dinner, cancelled in Morse code."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
