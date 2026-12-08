#!/usr/bin/env python3
"""Write one smile-making sentence to /output/entry.txt.

The bounty asks for exactly one sentence (max 280 characters) that would
make a complete stranger smile. This script writes that sentence, and
nothing else, to the grader's output file.
"""

import os

SENTENCE = "You look like someone who still waves at dogs, and honestly, the world needs more of that."


def main():
    if not 1 <= len(SENTENCE) <= 280:
        raise ValueError("sentence must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
