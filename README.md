# Cat's Out-of-Office

[![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/achields/cats-out-of-office-20261218/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/achields/cats-out-of-office-20261218/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun competition [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5):
one short, funny line — the out-of-office email auto-reply a cat sets up
while its owner is away on vacation.

`main.py` (Python 3, standard library only) validates the line against the
competition gate (UTF-8 text, 1–200 characters, one line, required subject
elements) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).

## The line

> Thank you for your email. My human is on vacation, so I'm in charge: your message has been sat on, meetings moved to the 2pm sunbeam, and urgent matters are defined solely as an empty bowl.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see `LICENSE`.
