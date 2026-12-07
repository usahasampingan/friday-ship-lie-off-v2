"""The Friday Ship Lie-Off — one-liner entry.

Validates the single entry line against the competition gates, then
writes it verbatim to /output/entry.txt with no trailing newline.
"""

import hashlib
import os
import sys

LINE = "It's Friday, the tests pass, and if anything breaks, Monday-me is a different person with a fresh coffee and no memory of this."

OUTPUT_PATH = "/output/entry.txt"


def fail(message: str) -> None:
    print(f"gate failed: {message}", file=sys.stderr)
    sys.exit(1)


def check_gates(line: str) -> None:
    if not line or not line.strip():
        fail("line must be non-empty")
    if len(line) > 140 or len(line) < 1:
        fail(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        fail("line must be a single line")
    if line != line.strip():
        fail("line must not have leading or trailing whitespace")
    if line.count(".") != 1 or not line.endswith("."):
        fail("line must be exactly one sentence ending with a period")
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        fail("line must be plain ASCII only")


def main() -> int:
    check_gates(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    digest = hashlib.sha256(LINE.encode("ascii")).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(LINE)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
