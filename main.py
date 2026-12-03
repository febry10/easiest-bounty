#!/usr/bin/env python3
"""The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt.

The word: "apricity" — the warmth of the sun on a cold winter's day.
Chosen against the judge's brief, most important first:
  1. Exactly one real word.
  2. It lands in one breath: a whole feeling (cold air, warm sun) in
     eight letters — beauty and surprise at once.
  3. It carries charge, not filler: warmth against cold is felt, not read.
  4. Fresh and unexpected: a rare 17th-century word, not the obvious
     first word anyone reaches for (love, serendipity, petrichor).
  5. It stands alone: no explanation or context needed to feel it.
"""

import os

WORD = "apricity"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, done by the program itself before writing: the entry
    # must be UTF-8 text of 1 to 280 characters, not only white space,
    # and exactly one word.
    assert WORD and not WORD.isspace(), "word must not be empty"
    assert len(WORD) <= 280, "word exceeds the 280-character gate"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
