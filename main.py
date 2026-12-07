#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os
from pathlib import Path

LINE = (
    "I ran the numbers in every universe at once, "
    "and in 14,000,000 of them you still haven't replied to my email."
)


def main() -> None:
    os.umask(0o022)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
