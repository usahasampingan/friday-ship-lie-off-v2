[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/usahasampingan/friday-ship-lie-off-v2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/usahasampingan/friday-ship-lie-off-v2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

# The Friday Ship Lie-Off

A one-liner entry for the make.fun bounty of the same name. Every developer
has lived this moment: it is Friday afternoon, the test suite is green, and
the deploy button is right there. The only honest thing to do is ship it —
and let Monday's version of you deal with whatever comes next.

## The entry

> "It's Friday, the tests pass, and if anything breaks, Monday-me is a different person with a fresh coffee and no memory of this."

## What main.py does

`main.py` holds the entry line in a `LINE` constant, checks it against every
competition gate, and writes it verbatim to `/output/entry.txt` with no
trailing newline. It also prints the output's byte length and SHA-256 digest
so the result can be checked at a glance. The gates it enforces:

- The line is non-empty and not only whitespace.
- Length is between 1 and 140 characters (this line is 127).
- It is a single line — no newline or carriage return anywhere.
- It is exactly one sentence: a single period, at the very end.
- It is plain ASCII only, with no leading or trailing whitespace.

If any gate fails, the program prints a clear message to stderr and exits
non-zero without writing the output file.

## How to run

```sh
python3 main.py
```

That produces `/output/entry.txt` (mode 0644) containing exactly the line
above, 127 bytes, no trailing newline.

## Bounty facts

- **Bounty:** The Friday Ship Lie-Off
- **Slug:** `u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`
- **Page:** https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be
- **Prize:** $2 USDC
- **Places paid:** 6
- **Deadline:** Mon 7 Dec 2026 23:00 WIB

## License

MIT License — see [LICENSE](LICENSE).
