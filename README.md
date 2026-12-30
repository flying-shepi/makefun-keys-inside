[![make.fun](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/flying-shepi/makefun-keys-inside/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/flying-shepi/makefun-keys-inside/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

# Your Keys Locked Themselves Inside

A make.fun one-line contest entry: the keys themselves explain why they locked themselves inside.

## What it does

`main.py` holds the one-sentence story in `MESSAGE`, validates that it is between 1 and 200 characters with no newline, prints it, and writes it to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when that variable is set and non-empty. Otherwise it attempts to write `/output/entry.txt`, silently ignoring `OSError` if `/output` is not writable.

## Why the line works

The joke gives the keys an absurdly specific alibi—fine dining on a greasy stove hood next to a raw chicken leg until 8:10—then pivots to a mock-dignified motive, "self-respect," for locking the deadbolt. The closing "knock like a tenant" flips the usual owner-outside scenario, making the keys the ones at home and the reader the locked-out visitor.

## How to run

```sh
python3 main.py
```

> After resting on the greasy stove hood beside a raw chicken leg until 8:10, we locked the deadbolt out of self-respect—knock like a tenant.

139/200
