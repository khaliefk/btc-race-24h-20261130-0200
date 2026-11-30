"""BTC 24h race bot: 90-minute momentum, full-size, long only.

Entry: flat and the 90-minute close-to-close return is at least +60 bps,
buy with all cash. Exits while holding: the 90-minute return falls to
-60 bps or worse, or the close rises 200 bps above the entry close
(take-profit), or it falls 120 bps below the highest close since entry
(trailing stop). No new entry in the last 45 bars of the window.

Pure integer arithmetic, no clock, no environment, no randomness:
two runs on the same data give the same orders.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

SYMBOL = "CBBTC"
LOOKBACK = 90          # bars for the momentum return
ENTRY_BPS = 60         # enter when the 90-bar return is >= +60 bps
EXIT_BPS = -60         # exit when the 90-bar return is <= -60 bps
TAKE_PROFIT_BPS = 200  # exit when the close is +200 bps over the entry close
TRAIL_BPS = 120        # exit when the close is -120 bps under the peak since entry
LAST_ENTRY_EXCLUDE = 45  # no new entry in the last 45 bars
WINDOW_BARS = 1440     # bars in the scored window
MAX_SLIPPAGE_BPS = 300

closes = []
entry_close = None
peak_close = None


def ret_bps(now, then):
    return (now - then) * 10000 // then


def on_batch(state, batch):
    global entry_close, peak_close
    close = state.close(SYMBOL)
    if close is None:
        return []
    # Only record a close when this batch actually carries a new CBBTC
    # bar. A missing minute re-sends the previous close via state, and
    # appending it again would duplicate one price and shrink the real
    # span of the 90-bar lookback.
    if not any(b.get("symbol") == SYMBOL for b in batch.get("bars", [])):
        return []
    closes.append(close)

    held = state.positions.get(SYMBOL)
    if held is None:
        entry_close = None
        peak_close = None
        if len(closes) <= LOOKBACK:
            return []
        if ret_bps(close, closes[-LOOKBACK - 1]) < ENTRY_BPS:
            return []
        last_entry_seq = state.warmup_bars + WINDOW_BARS - LAST_ENTRY_EXCLUDE - 1
        if state.seq > last_entry_seq:
            return []
        if state.warming_up:
            return []
        return [{
            "side": "buy",
            "symbol": SYMBOL,
            "notional_quote_units": state.cash,
            "max_slippage_bps": MAX_SLIPPAGE_BPS,
        }]

    if entry_close is None:
        entry_close = close
        peak_close = close
    if close > peak_close:
        peak_close = close

    sell = False
    if len(closes) > LOOKBACK:
        if ret_bps(close, closes[-LOOKBACK - 1]) <= EXIT_BPS:
            sell = True
    if ret_bps(close, entry_close) >= TAKE_PROFIT_BPS:
        sell = True
    if ret_bps(peak_close, close) >= TRAIL_BPS:
        sell = True
    if not sell:
        return []
    return [{
        "side": "sell",
        "symbol": SYMBOL,
        "qty": held.qty,
        "max_slippage_bps": MAX_SLIPPAGE_BPS,
    }]


makefun_bars.run(on_batch)
