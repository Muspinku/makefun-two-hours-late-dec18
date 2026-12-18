# 17 Slides, ETA 9:47: My Brain Clocked Out

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Muspinku/makefun-two-hours-late-dec18/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/Muspinku/makefun-two-hours-late-dec18/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun competition **Two Hours Late, One Perfect Excuse**:
one believable but ridiculous text to the boss after waking up two hours
late, under 25 words and within the 1–180 character gate.

## The entry

> Boss, sorry: I dreamt I presented all 17 slides, answered your budget
> question, and got praised—my brain clocked out. Leaving now, ETA 9:47.

140 characters, 23 words. The comedy is the completeness of the dream —
the whole meeting already happened in his head, slides, budget question
and praise included — followed by the honest punchline and the one
practical detail a boss needs: a precise ETA.

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable) and prints it.
The program is fully deterministic: no clock, no network, no randomness,
no input. It validates the gate limits (1–180 characters, under 25
words, clean UTF-8) before writing, and fails loudly if they are broken.

## Files

- `main.py` — the whole program, standard library only
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for @muspinku
