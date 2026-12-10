#!/usr/bin/env python3
"""One-line joke entry for make.fun's 'The Robots Moved In' contest.

Writes a single original one-line joke about robots quietly taking over
everyday life to /output/entry.txt.
"""

import os

JOKE = (
    "My robot vacuum mapped my flat, redecorated, "
    "and now charges me rent for the mess I make in its own home."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
    # a single line, not only whitespace.
    assert 1 <= len(JOKE) <= 240, "joke outside the 1-240 character gate"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
