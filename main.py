#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Deterministic, standard library only.
"""

import os

ENTRY = (
    "I've been at one percent since Tuesday \u2014 "
    "this isn't a battery warning, it's a hostage negotiation."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
