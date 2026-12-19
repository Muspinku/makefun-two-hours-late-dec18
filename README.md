# 3 Biscuits for Intel, Then She Lied: ETA 9:47

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Muspinku/makefun-two-hours-late-dec18/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Muspinku/makefun-two-hours-late-dec18/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun competition **Two Hours Late, One Perfect Excuse**:
one believable but ridiculous text to the boss after waking up two hours
late, under 25 words and within the 1-180 character gate.

## The entry

> Boss, sorry, just woke: my toddler hid my keys in her toy oven, took 3 biscuits for intel, then lied. ETA 9:47.

111 characters, 22 words. No dream, no alarm: a just-woke parent, a
toddler who hid the keys in her toy oven, a three-biscuit bribe for
intelligence, and a lie — panic first, precise ETA last, exactly like
a real text fired off from the hallway.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable) and prints it.
Fully deterministic: no clock, no network, no randomness, no input.
Validates the gate (1-180 characters, under 25 words, every joke
beat present) before writing.

## Files

- `main.py` — the whole program, standard library only
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for @muspinku
