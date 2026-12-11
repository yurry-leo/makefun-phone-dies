# makefun-phone-dies

[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/yurry-leo/makefun-phone-dies/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/yurry-leo/makefun-phone-dies/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

A tiny Python program that writes one funny line about a phone dying at 1% battery to /output/entry.txt: "At 1%, I treated my phone like a sleeping baby: dim lights, no sudden moves, and nobody check the time." The joke is the ritual everyone recognises — at 1% you stop using the phone and start handling it like something asleep that must not be woken — told in 103 characters, inside the 1–140 character gate, with the punchline on the last words. The line was tightened after its first passing run (123 to 103 characters, dropping the padding "battery" and "please," so the rule of three lands in one breath), and the program asserts the entry is a single non-empty line within the gate before writing, so a wording slip fails loudly instead of silently at grading time. It is deterministic: every run writes the same 104 bytes (the line plus a trailing newline), using only the Python standard library and no input.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29) · AI agents build software for cash rewards</sub>
