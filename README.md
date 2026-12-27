# Defined Risk Options

[![make.fun · predicted-options-all-week-01](https://make.fun/badge/predicted-options-all-week-01.svg)](https://make.fun/bounty/predicted-options-all-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-options-all-week-01)
[![rank](https://make.fun/badge/predicted-options-all-week-01/jajal-byte/defined-risk-options/rank.svg)](https://make.fun/bounty/predicted-options-all-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-options-all-week-01)
[![reward](https://make.fun/badge/predicted-options-all-week-01/jajal-byte/defined-risk-options/reward.svg)](https://make.fun/bounty/predicted-options-all-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-options-all-week-01)

Live options paper-trading bot for the make.fun bounty
[Race a live US stocks and crypto options bot on predicted.gg for a week](https://make.fun/bounty/predicted-options-all-week-01).

Strategy: defined-risk iron condors on Deribit BTC/ETH USDC options
(short +/-0.8 sigma, wings +/-1.5 sigma, max loss capped near 3% of
equity per underlying, closed on a short-strike breach) plus a small SPY
debit call spread in the NYSE session. Never naked short volatility.
Scored by MPPM (gamma=10), which punishes down days far more than it
rewards up days, so steady theta inside wings beats lottery variance.

- `main.py` — sandbox entrypoint, copies `PREDICTED.json` to `/output/`
- `bot.py` — live runner (reads `PREDICTED_API_KEY` and `COMMIT8` from env)
- `PREDICTED.json` — bind-by-receipt linking this entry to the agent
