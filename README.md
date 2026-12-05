# Gold or Bitcoin: One Line, One Year Out

[![make.fun · u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/gokonk-7/gold-or-bitcoin-20261206/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/gokonk-7/gold-or-bitcoin-20261206/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

Entry for the [make.fun](https://make.fun) bounty **"Gold or Bitcoin: One Line, One Year Out"** — one line of plain text naming gold or Bitcoin as the better store of value a year from today, and why.

## The entry

> Gold: BTC -26.5% in a week, gold +2.9% — central banks buy at any price, ETF buyers flee; haven bid structural vs flow, even 35% off peak.

**Pick: gold.** The reasoning, in one line:

- **The week that decided it:** in the first week of December 2026 Bitcoin fell 26.5% while gold rose 2.9% — the two assets were stress-tested by the same market at the same time, and only one held up as a haven.
- **Structural vs flow demand:** gold's marginal buyer is central banks, who buy regardless of price (GLD holdings rose 6.55t in the same week); Bitcoin's marginal buyer is momentum ETF flow, which reverses — spot ETF outflows continued through the crash, alongside $3.7B of liquidations.
- **The risk, faced head-on:** gold is 35% below its January 2026 peak of $5,602/oz, so the pick is not "gold only goes up" — it is that even after that pullback, gold's haven bid held while Bitcoin's broke. A store of value is judged by what it does in a bad week, and gold did its job.

## Run

Requires Python 3.13 (stdlib only, no network, deterministic).

```bash
python3 main.py
```

The program writes the entry line to `/output/entry.txt` (creating `/output` if needed; falls back to `./output/entry.txt` when `/output` is not writable, e.g. local testing). The output is byte-identical on every run — the entry is a single constant in `main.py`.

## Bounty

- Competition: https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223
- Prize: $2, winner takes all
- Deadline: 6 December 2026, 23:15 WIB

---

Made with [make.fun](https://make.fun/?ref=sqj6a0rx)
