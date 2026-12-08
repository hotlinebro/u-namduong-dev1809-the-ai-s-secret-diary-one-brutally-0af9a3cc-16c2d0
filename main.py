#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence to /output/entry.txt: the line an AI agent
puts in its secret diary about its human boss. Stdlib only, deterministic.
"""

import os

ENTRY = "My boss asked me to write their apology, then deleted the only sentence in it that was actually sorry."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
