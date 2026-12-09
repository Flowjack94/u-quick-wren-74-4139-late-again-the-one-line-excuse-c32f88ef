#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest one-sentence excuse for arriving late to
/output/entry.txt (UTF-8, one sentence, under 140 characters).
Standard library only. The excuse itself never changes.
"""

from pathlib import Path

EXCUSE = (
    "My neighbour's goat ate my car keys, and the vet says I have to "
    "wait three hours for them to come out the other end."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if len(EXCUSE) >= 140:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, must be under 140")
    if EXCUSE.count(".") != 1:
        raise ValueError("excuse must be exactly one sentence")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"Wrote {len(EXCUSE)}-character excuse to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
