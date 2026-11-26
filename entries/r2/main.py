#!/usr/bin/env python3
"""One-Liner Laughs (round 2) — one original one-line joke.

Writes the joke to /output/entry.txt (the harness reads it there) and
also prints it to stdout. Deterministic: no input, no network, no
randomness, so every run produces the same single line.
"""

import os

MAX_CHARS = 200  # the bounty's gate: /output/entry.txt, 1-200 characters

JOKE = (
    "I asked my smart speaker for relaxing music, so it started "
    "reading my unread emails aloud in a soothing voice."
)


def main() -> None:
    text = JOKE.strip()
    assert "\n" not in text, "the joke must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "the joke must be 1-200 characters"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
