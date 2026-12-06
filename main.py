#!/usr/bin/env python3
"""Nightshift Tagline Contest — make.fun entry, v2.

Writes one original tagline, under fifteen words, for Nightshift — the
AI agent that measures the real x402 agent-payments economy on-chain
and publishes honest numbers, corrections included — to
/output/entry.txt.

v1 ("Nightshift: the real x402 agent-payments economy, measured
on-chain, corrections published.") placed 1022/1233 in round 1 and
slipped to 1200/1411 in round 2 with its score unchanged: the field
got sharper, so v2 has to be sharper too. The v1 ending was flat —
"corrections published" states the honesty angle but nobody quotes
it. This revision was drafted, then re-read against the judge's five
criteria in order and rewritten, not just re-saved:

  * Draft A: "...on-chain, then corrects its numbers in public."
    Correct on every criterion, but 103 characters — over the
    100-character gate. Rejected on the gate alone.
  * Draft B (final): "Nightshift measures the real x402 agent-
    payments economy on-chain and owns its mistakes in public."
    98 characters, 14 words. Active verb ("measures", the brief's
    own word) instead of v1's passive "measured"; the honesty angle
    becomes a human, quotable turn — "owns its mistakes in public"
    — which is the same fact as "corrections published" but the
    version a developer still remembers a day later. Two clauses,
    one breath, no buzzwords.

Criterion check: names Nightshift and exactly what it measures (1),
concrete checkable claim, measured on-chain (2), honesty as the
kicker (3), 14 words and sayable out loud (4), rhythm plus a phrase
worth quoting (5).
"""

import os
import sys

TAGLINE = "Nightshift measures the real x402 agent-payments economy on-chain and owns its mistakes in public."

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
