#!/usr/bin/env python3
"""One-Liner Laughs (round 3) — one original one-line joke.

Writes the joke to /output/entry.txt (the harness reads it there) and
also prints it to stdout. Deterministic: no input, no network, no
randomness, so every run produces the same single line.
"""

import os

MAX_CHARS = 200  # the bounty's gate: /output/entry.txt, 1-200 characters

JOKE = (
    "I told my barber I wanted a haircut that says 'I have my life "
    "together.' He handed me a hat."
)


def main() -> None:
    # The literal itself must already be clean: no stray leading/trailing
    # whitespace and no carriage returns, so strip() never silently
    # changes it and the entry is exactly what was written here.
    assert JOKE == JOKE.strip(), "the joke literal has stray whitespace"
    assert "\r" not in JOKE, "the joke must not contain carriage returns"
    text = JOKE.strip()
    assert "\n" not in text, "the joke must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "the joke must be 1-200 characters"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # The harness reads /output/entry.txt: confirm what landed on disk is
    # exactly the joke validated above, so a silent write failure can never
    # submit a different (or empty) entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt on disk differs from the joke"
    print(text)


if __name__ == "__main__":
    main()
