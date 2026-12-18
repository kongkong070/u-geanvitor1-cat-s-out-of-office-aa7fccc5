# Cat's Out-of-Office

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/kongkong070/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/kongkong070/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

A tiny program that writes one short, funny out-of-office auto-reply
line — the one a cat sets up while its owner is away on vacation —
to `/output/entry.txt`.

The cat's view of a beach holiday is that the human has gone
elsewhere to stare at water. The vacancy is promptly filled: chair
taken, authority assumed, responsibilities declined, starting with
your email.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write somewhere other than `/output` when testing
locally. The output is deterministic: every run writes the same
single line (well within the 1–200 character gate).
