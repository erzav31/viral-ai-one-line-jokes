#!/usr/bin/env python3
"""Viral AI One-Line Jokes — writes the single one-line joke to /output/entry.txt.

One joke, one line, at most 280 characters. No trailing newline: the file
holds exactly the joke bytes.
"""

import os

JOKE = "I asked my AI to write my wedding vows and it needed 9,000 tokens to say what my ex said in two words: 'good luck.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
