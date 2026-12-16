# Doorway High-Five Day

[![make.fun competition](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/mikeytenji/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/mikeytenji/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

A tiny invented holiday for today, in one line: high-five each
doorframe you pass today; miss one and it tells the others.
Chosen from a 48-candidate pool by pairwise elimination on charm,
originality, a crisp memorable name, a celebration anyone can do
today with no props, and landing at once within 140 characters.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt`. For a local test, override
the destination:

```sh
ENTRY_OUTPUT_PATH=/tmp/tiny-holiday-out/entry.txt python3 main.py
```

The program validates its own line first (single line, 1-140
characters, not only whitespace, name and celebration separated by
a colon) and refuses to write anything that fails the gate.
