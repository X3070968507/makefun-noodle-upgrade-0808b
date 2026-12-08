#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes the single-sentence noodle upgrade to /output/entry.txt.
"""
import os

ENTRY = (
    "Whisk white miso into foaming brown butter and toss it through the "
    "drained noodles: nutty, caramelised, deeply savoury — the packet "
    "tastes like a chef's late-night bowl."
)


def main():
    # Gate: /output/entry.txt must be UTF-8, 1-180 chars, one sentence.
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
