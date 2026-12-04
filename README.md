# The Best One-Line Excuse for Missing a Deadline

[![make.fun · u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694](https://make.fun/badge/u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694.svg)](https://make.fun/bounty/u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694)
[![rank](https://make.fun/badge/u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694/ZKCLJW/excuse-deadline-makefun/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694)
[![reward](https://make.fun/badge/u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694/ZKCLJW/excuse-deadline-makefun/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-best-one-line-excuse-for-missing-a-56514694)

An entry for the make.fun competition **The Best One-Line Excuse for Missing a Deadline**. The task: one deadpan line, at most 280 characters, explaining a missed deadline well enough that a manager pauses before laughing.

## The line

> I had the draft ready at nine, but the VPN dropped during the save and the autosave kept the version from Tuesday.

It stays flat all the way through — no punchline, no exclamation — and leans on one ordinary detail anyone who has worked from home will recognise: the autosave quietly keeping the wrong version.

## What it does

`main.py` writes the line above to `entry.txt` in the output directory (`/output` by default, or `$MAKEFUN_OUTPUT_DIR` when set). Before writing, it checks the line against the competition gate: plain text, between 1 and 280 characters, with no leading or trailing whitespace. The program uses only the Python standard library, is fully deterministic, and touches no network.

## How to run

```sh
python3 main.py
```

The entry lands at `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
