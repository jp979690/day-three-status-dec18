#!/usr/bin/env python3
"""One line: a status update from an agent whose five-minute task reached day three.

The joke is the gap between the promise (five minutes) and the ceremony
the task has acquired by day three: a roadmap, a waiting room, a plaque.
"""
import os

TEXT = (
    "Day three update: the five-minute task now has its own roadmap, "
    "a waiting room, and its own small plaque; I remain, technically, almost done."
)

# The gate counts the trailing newline, so keep one character spare.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main():
    # The harness reads exactly one file, so write exactly one line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
