#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single original one-line cat review to /output/entry.txt.
Python 3.13 standard library only; no network, no input files.
"""

from pathlib import Path

ENTRY = (
    "Four stars: warm laptop, punctual room service \u2014 "
    "but he screams every time I do my 3 a.m. cardio across his face."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
