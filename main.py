"""The Friday Ship Lie-Off — make.fun one-liner entry.

Writes the entry line to /output/entry.txt after validating it against
the competition's gates: one sentence, a single line, plain ASCII, and
between 1 and 140 characters long.
"""

from __future__ import annotations

import os
import sys

LINE = "It's Friday, the tests pass, and if anything breaks, Monday-me is a different person with a fresh coffee and no memory of this."

MIN_LENGTH = 1
MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless *line* passes every competition gate."""
    if not isinstance(line, str):
        raise ValueError("entry line must be a string")
    stripped = line.strip()
    if not stripped or stripped != line:
        raise ValueError("entry line must not be empty, blank, or padded with whitespace")
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if any(ch in line for ch in ("\n", "\r")):
        raise ValueError("entry line must be a single line")
    if not line.endswith(".") or line.count(".") != 1:
        # Only one period is allowed in total: a second sentence would add
        # another one, and so would abbreviations or decimals, so the line
        # keeps none of those.
        raise ValueError("entry line must be exactly one sentence ending with '.'")
    try:
        encoded = line.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry line must be plain ASCII") from exc
    if len(encoded) != len(line):
        raise ValueError("entry line must be plain ASCII")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
