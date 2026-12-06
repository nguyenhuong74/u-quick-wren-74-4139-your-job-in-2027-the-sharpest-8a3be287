#!/usr/bin/env python3
"""Write one sharp line about a specific job in 2027."""

import os
from pathlib import Path

LINE = (
    "By 2027 junior lawyers will bill six minutes not to read the email, "
    "but to prove AI didn't invent the case it cited."
)


def validate(line: str) -> None:
    """Enforce the gate: 1-140 UTF-8 characters, one sentence, one line."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or sum(line.count(mark) for mark in ".!?") != 1:
        raise ValueError("line must be a single sentence on one line")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exact bytes with no trailing newline so runs are identical.
    (output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
