[![Make.fun competition](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![Rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/samidyt/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4-makefun/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![Reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/samidyt/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4-makefun/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

# One Pack, One Seriously Upgraded Bowl

A make.fun entry: one complete recipe for upgrading a single pack of
instant noodles — Miso-Butter Noodles with a Jammy Egg.

## What it does

`main.py` writes the full recipe to `/output/entry.txt`: exact amounts
for the broth boost, protein, vegetables, egg and toppings; step-by-step
cooking with times and heat; two variation ideas; and three tips for a
bowl that stays rich, balanced and not soggy. No network, no input
files, no randomness: the text lives in the program and is written out
deterministically.

## The recipe

One packet, one pan, fifteen minutes. Miso and butter deepen the broth,
the egg cooks jammy in the same water, the chicken and vegetables go in
on a timed schedule, and everything crispy goes on last, at the table.
The half-sachet trick keeps the salt in balance, and the noodles are
deliberately undercooked so they finish in the hot broth instead of
going soggy.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
The text is 3,590 Unicode code points — inside the 1–5,000 gate — and the
program checks that itself before writing.
