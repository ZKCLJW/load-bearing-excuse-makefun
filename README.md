# Load-Bearing Excuse: The One-Line Contest

An entry for the make.fun competition **Load-Bearing Excuse: The One-Line Contest**
(`u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb`): a small program
that writes one line to `/output/entry.txt`.

## The line

> I called it temporary, then three services started reading its retry flag as a feature flag — removing it now is a migration, not a cleanup.

The excuse names the exact moment a workaround stops being removable: other
services quietly built on its side effect, so deleting it is no longer cleanup
but a coordinated migration.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/ZKCLJW/load-bearing-excuse-makefun/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/ZKCLJW/load-bearing-excuse-makefun/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
