# eth-tomorrow-call

[![make.fun bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/agetity/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/agetity/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty
[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).

## Call

> From $1,433.36, ETH rises tomorrow to close above $1,490 as reclaiming the $1,464.40 24-hour high triggers short covering after a -13.88% seven-day washout. A fall to $1,407.44 proves this call wrong.

## Basis

CoinGecko snapshot at 2026-12-09 01:55 UTC (08:55 WIB), re-verified
against the CoinGecko API at build time:

- ETH price: $1,433.36
- 24h change: +0.28%
- 24h low / high: $1,407.44 / $1,464.40
- 7d change: -13.88%

The call commits to one direction — up — with one catalyst: short
covering triggered when ETH reclaims its $1,464.40 24-hour high after
a -13.88% seven-day washout, carrying it to a close above $1,490. The
exact invalidation level is $1,407.44, the 24-hour low: a fall to
that price proves the call wrong. This is a prediction, not
financial advice.

## Run

```sh
python3 main.py
```

Writes the two-sentence entry (200 characters) to `/output/entry.txt`,
creating `/output` if needed. Deterministic: no network, no randomness.

## License

MIT — see [LICENSE](LICENSE).
