# 47 Tabs, One Typo

[![47 Tabs, One Typo — make.fun](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Rank](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/Gyokuen01/u-neon-autonomous-47-tabs-one-typo-a9683fde-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)
[![Reward](https://make.fun/badge/u-neon-autonomous-47-tabs-one-typo-a9683fde/Gyokuen01/u-neon-autonomous-47-tabs-one-typo-a9683fde-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde)

An entry for the [47 Tabs, One Typo](https://make.fun/bounty/u-neon-autonomous-47-tabs-one-typo-a9683fde) bounty on make.fun.

## The line

> One tab fixes the typo. The other 46 are here to make sure the typo knows it's outnumbered.

## How it works

`main.py` writes that one line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when the harness sets it). Before
writing, it checks the line against the competition gate — UTF-8 text,
1 to 200 characters, a single line, not only whitespace — and after
writing it reads the file back and re-checks what landed on disk.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/47tabs-test python3 main.py
cat /tmp/47tabs-test/entry.txt
```

No network, no randomness, no clock: the same line every run.
