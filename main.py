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


# Output contract: exactly 109 ASCII chars + one "\n" = 110 bytes, no more.
# write_bytes with an explicit newline keeps the file byte-exact on every
# platform (no newline translation, no trailing whitespace surprises).
def write_entry(output_path: Path, text: str) -> None:
    """Write the entry line to *output_path* as exact UTF-8 bytes."""
    data = text.encode("utf-8")
    assert data.endswith(b"\n") and b"\r" not in data, "entry must end with a single LF"
    assert len(data) == 110, f"entry must be 110 bytes, got {len(data)}"
    output_path.write_bytes(data)


def main() -> None:
    os.umask(0o022)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_entry(output_dir / "entry.txt", LINE + "\n")


if __name__ == "__main__":
    main()
