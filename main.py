#!/usr/bin/env python3
"""The One Percent Excuse (make.fun).

Writes the laptop's one-line excuse for dying at one percent battery
to /output/entry.txt.

Deterministic by design: the line is a constant in this file. No
randomness, no clock, no network, no input — every run writes the
exact same bytes.
"""

import os

ENTRY = "I held one percent back as my severance package \u2014 tell my tabs I died negotiating."


def main() -> None:
    """Write the entry line to /output/entry.txt, no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
