#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (<=200 chars, UTF-8, single line) describing a cat
to /output/entry.txt. Deterministic: fixed output, no randomness,
no network, stdlib only.
"""

import os

LINE = (
    "Judge, meet Pickles: a three-legged ginger who opens the butter "
    "dish with one paw, ate my basil down to one accusatory leaf, and "
    "sleeps in the sink, never the bed I bought him."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
