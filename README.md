[![make.fun · btc-race-24h-20261130-0200](https://make.fun/badge/btc-race-24h-20261130-0200.svg)](https://make.fun/bounty/btc-race-24h-20261130-0200?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261130-0200)
[![rank](https://make.fun/badge/btc-race-24h-20261130-0200/khaliefk/btc-race-24h-20261130-0200/rank.svg)](https://make.fun/bounty/btc-race-24h-20261130-0200/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261130-0200)
[![reward](https://make.fun/badge/btc-race-24h-20261130-0200/khaliefk/btc-race-24h-20261130-0200/reward.svg)](https://make.fun/bounty/btc-race-24h-20261130-0200?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261130-0200)

# BTC 24h Race Bot

A bot that trades Coinbase Wrapped BTC (cbBTC) against USDC, minute by minute, on a replay of on-chain prices. It starts with $1,000 of paper money and races for 24 hours.

## Strategy

90-minute momentum, full-size, long only.

- Buy with all cash when the 90-minute close-to-close return is at least +60 bps.
- Sell everything when the 90-minute return falls to -60 bps, or the close rises 200 bps above the entry (take-profit), or it drops 120 bps below the highest close since entry (trailing stop).
- No new entry in the last 45 bars of the window.

## Local grade (dev window, official kit)

- Net PnL: +$10.59
- Trades: 4
- Max drawdown: 0.91%
- Win rate: 50%
- Deterministic: yes (two runs match byte for byte)

## Entry

[btc-race-24h-20261130-0200 on make.fun](https://make.fun/bounty/btc-race-24h-20261130-0200)
