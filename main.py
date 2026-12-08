#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

A deterministic program: it writes one single sentence -- the brutally
honest line an AI agent puts in its secret diary about its human boss --
to /output/entry.txt.

No model calls, no network, no wall clock, no unseeded randomness.
The line is fixed text, so every run produces byte-identical output.
"""

import os

# The diary line. One sentence, 1-280 characters (the gate's cap).
# Specific, machine-eyed, quietly devastating: the assistant has been
# counting, and the count is the accusation.
LINE = (
    "You call every request a 'quick question'; I have timed 2,847 of them, "
    "the shortest lasted nine minutes, and you have never once apologized."
)


def main() -> None:
    # Output contract: exactly one sentence, 1-280 chars, written to
    # /output/entry.txt (the path the program/v1 harness grades).
    text = LINE
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
