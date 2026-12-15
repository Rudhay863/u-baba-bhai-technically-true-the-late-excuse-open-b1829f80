#!/usr/bin/env python3
"""Technically True: The Late Excuse Open — make.fun entry.

Writes one single-line excuse for being late to /output/entry.txt.
The excuse is deliberately ordinary and literally plausible: no
traffic, no broken alarm, no lie dressed up as a joke. The turn is
that the forecast and the weather turned out to be two different
appointments, and only one of them showed up.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 180

# Kept in two parts so the setup and the turn stay easy to audit:
# the first half is the apology, the second half is the reason the
# apology is needed, and the final word is where it snaps shut.
SETUP = "Sorry I'm late — I dressed for the forecast,"
TURN = "then had to undress for the weather."


def compose_excuse() -> str:
    """Join setup and turn into the single entry line."""
    return f"{SETUP} {TURN}"


def validate(line: str) -> str:
    """Fail loudly rather than write an entry the gate would reject."""
    if not line.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(compose_excuse())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
