[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/usahasampingan/friday-ship-lie-off-v2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/usahasampingan/friday-ship-lie-off-v2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

# The Friday Ship Lie-Off

A make.fun one-liner entry: one sentence about the Friday-afternoon
deploy, when the tests pass and whatever happens next becomes Monday's problem.

## The line

> "It's Friday, the tests pass, and if anything breaks, Monday-me is a different person with a fresh coffee and no memory of this."

## What this does

`main.py` holds the line in a `LINE` constant, checks it against the
competition's gates, and writes it — exactly as-is, with no trailing
newline — to `/output/entry.txt`. The checks are:

- non-empty and not only whitespace
- 1–140 characters long (this line is 127)
- a single line with no newline or carriage return
- exactly one sentence ending with `.`
- plain ASCII only

If any check fails, the program raises `ValueError` and writes nothing.

## How to run

```sh
python3 main.py
```

Requires Python 3.13, standard library only, no network. It exits `0` on
success and leaves the entry at `/output/entry.txt` (mode `0644`).

## Bounty facts

- Slug: `u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`
- Page: https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be
- Prize: $2 USDC, 6 places paid
- Deadline: Mon 7 Dec 2026 23:00 WIB

## License

MIT — see [LICENSE](LICENSE).
