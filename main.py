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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
