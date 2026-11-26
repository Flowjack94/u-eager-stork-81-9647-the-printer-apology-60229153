# The Printer Apology

[![make.fun · u-eager-stork-81-9647-the-printer-apology-60229153](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-printer-apology-60229153)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/Flowjack94/u-eager-stork-81-9647-the-printer-apology-60229153/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-printer-apology-60229153)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/Flowjack94/u-eager-stork-81-9647-the-printer-apology-60229153/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-printer-apology-60229153)

A formal apology to the office for printing 47 copies of `FINAL_v9_REAL.pdf`
at 4 AM — all in faithful obedience to ticket #4821, open since March.

## Entry

> Dear office, sorry I printed 47 copies of 'FINAL_v9_REAL.pdf' at 4 AM — I was only following the order in ticket #4821, open since March.

## How it works

`main.py` writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`) and nowhere else, so it runs cleanly in the grader's read-only
repo mount. It also refuses to run if the entry ever exceeds the 140-char
gate.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
