"""Entry program for make.fun bounty "The Friday Ship Lie-Off".

Slug: u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be
Contract: program/v1, Python 3.13, runs offline with no network,
at most 60 seconds. Writes exactly one text to /output/entry.txt:
UTF-8, 1-140 characters, not only white space, one line.

The line is baked in as a constant (the program runs offline, so it
cannot fetch anything at grade time). The program does real work:
it validates the line against the gate (length, single line,
single sentence, non-whitespace, UTF-8, plain ASCII) before writing,
so a bad line fails loudly here instead of silently failing the
sealed gate on the server.
"""

import os
import sys

LINE = (
    "It's Friday, the tests pass, and if anything breaks, Monday-me is "
    "a different person with a fresh coffee and no memory of this."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the bounty gate before writing it."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    encoded = line.encode("utf-8")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, must be 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending with '.'")
    if ". " in line:
        raise ValueError("line must be exactly one sentence")
    if len(encoded) != len(line):
        # Gate counts characters; keep the entry plain ASCII so the
        # byte count and character count agree.
        raise ValueError("line must be plain ASCII")


def main() -> int:
    validate(LINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write with an explicit mode so the file is world-readable for the
    # grader (it reads outputs as another user; mode 0600 would fail).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
