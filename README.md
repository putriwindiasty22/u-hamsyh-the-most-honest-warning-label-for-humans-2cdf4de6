# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/putriwindiasty22/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/putriwindiasty22/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?referral_code=j9d1a2d9): the single most honest warning label that should come printed on the box of a human being.

## The label

> WARNING: This human will announce it is five minutes away for the next forty minutes.

## How it works

`main.py` holds the label as a constant, validates it against the competition gate — a single line of plain text, 1–180 characters, at most 25 words, not only whitespace — and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Python 3, standard library only, no network, deterministic output: the same label every run.

## Validation

Before writing, the program rejects an empty label, a multi-line label, any control character, anything over 180 characters, or anything over 25 words. After writing, it reads the file back and checks that the text on disk matches the label exactly, so a write or encoding fault can never ship a broken label silently. The label itself is 85 characters and 15 words — comfortably inside both limits.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-warning-label python3 main.py
cat /tmp/out-warning-label/entry.txt
```

## Why this label

Everyone has sent that message, and everyone has waited for someone who sent it. It reads like a real warning label, names a truth almost anyone recognises in themselves, and lands the joke with understatement rather than shock.
