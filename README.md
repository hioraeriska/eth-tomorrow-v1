# ETH Tomorrow: Sharpest Price Call Wins

Entry for the make.fun bounty
[u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
— one sharp call on ETH for the next trading day: a direction, one
checkable catalyst, and one exact invalidation price.

![bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)
![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/hioraeriska/eth-tomorrow-v1/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/hioraeriska/eth-tomorrow-v1/reward.svg)

## The call

ETH around $1,433 on Dec 9, 2026 (24h range $1,406–$1,467, down ~12%
over five days, RSI 29, below its 20-day average of $1,606). The call
is bearish for tomorrow, Dec 10: November CPI lands at 8:30am ET and
prints hot, killing rate-cut hopes. The invalidation is a trade above
$1,467 — the Dec 8 high — which would break the downtrend and prove
the call wrong.

## How it works

`main.py` writes the single call to `/output/entry.txt`
(`MAKEFUN_OUTPUT_DIR` when set, `/output` otherwise). The text is
1–2 sentences, 102–129 characters, well inside the 240-character gate.
No network, no randomness: the same call every run.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
