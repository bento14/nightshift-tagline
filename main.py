"""Nightshift tagline entry.

Writes the single tagline for the Nightshift Tagline Contest to
/output/entry.txt. Nightshift measures the real x402 agent-payments
economy on-chain and publishes honest numbers, corrections included.

The gate requires 1-100 characters and under fifteen words, so the
tagline is checked against those limits before it is written.
"""

from pathlib import Path

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain and owns its mistakes in public."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the tagline to the entry file, creating its directory."""
    if not 1 <= len(TAGLINE) <= 100:
        raise ValueError("tagline must be 1-100 characters")
    if len(TAGLINE.split()) >= 15:
        raise ValueError("tagline must be under fifteen words")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TAGLINE, encoding="utf-8")


if __name__ == "__main__":
    main()
