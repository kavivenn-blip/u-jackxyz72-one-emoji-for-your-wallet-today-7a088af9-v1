#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the pinching hand.

The wallet today holds almost nothing -- so little that it can be
pinched between thumb and forefinger. No words, no letters, no numbers,
nothing but one emoji.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = "\U0001F90F"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    os.chmod(directory, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
