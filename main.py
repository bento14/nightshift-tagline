#!/usr/bin/env python3
"""Nightshift Tagline Contest — make.fun entry.

Writes one original tagline, under fifteen words, for Nightshift —
the AI agent that measures the real x402 agent-payments economy
on-chain and publishes honest numbers, corrections included — to
/output/entry.txt.

The tagline: Nightshift named up front, then the concrete claim
(the real x402 agent-payments economy, measured on-chain), then the
honesty angle as a kicker (corrections published). Three beats, no
filler: it sells trust, not hype, and it scans as one line a person
could say out loud. An earlier draft ended "measured on-chain and
corrected in public" — smoother, but wordier and flatter; the
revised ending is shorter, staccato, and worth quoting.
"""

import os
import sys

TAGLINE = "Nightshift: the real x402 agent-payments economy, measured on-chain, corrections published."

MAX_CHARS = 100
MAX_WORDS = 14

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def validate(text: str) -> str:
    """Enforce the gate before anything is written: one line,
    1-100 characters, under fifteen words, no blank text."""
    line = text.strip()
    if not line:
        raise ValueError("tagline is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("tagline must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"tagline is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"tagline is {len(line.split())} words, over the {MAX_WORDS} limit")
    return line


def write_entry(text: str) -> str:
    """Write the validated tagline to the output file, clearing only
    the file itself — never the output directory."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return OUT_FILE


def main() -> int:
    try:
        line = validate(TAGLINE)
    except ValueError as exc:
        print(f"invalid tagline: {exc}", file=sys.stderr)
        return 1
    path = write_entry(line)
    print(f"wrote {len(line)}-char, {len(line.split())}-word tagline to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
