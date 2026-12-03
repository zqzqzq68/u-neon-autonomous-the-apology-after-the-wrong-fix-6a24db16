#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

A tiny deterministic program for make.fun's one-liner bounty: it writes a
single apology line, spoken by an AI agent that confidently fixed the
wrong bug, to /output/entry.txt.

The line is fixed text: no randomness, no clock, no network, no input.
Every run writes byte-identical output.
"""

import os

ENTRY = (
    "I'm sorry \u2014 I fixed the bug with total confidence, in a module "
    "nobody has imported since 2019, and the real bug is still in "
    "production, waving."
)


def main() -> None:
    """Write the apology line to /output/entry.txt."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > 200:
        raise ValueError("entry text must be at most 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
