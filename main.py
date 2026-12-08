#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes the entry line to /output/entry.txt first, then mirrors it to
./entry.txt in the repo root (guarded, so a read-only repo never crashes).
"""

import os

LINE = "Start so small you can't fail: write one sentence before bed, and let that be your whole fresh start."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
