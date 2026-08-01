# Quotex EMA+RSI 1M Strategy

This strategy is designed for 1-minute (1M) charts and can be used for short-term CFD or binary-style trading on platforms such as Quotex. It pairs a trend filter (EMAs) with momentum confirmation (RSI) and uses ATR-based stops appropriate for very short timeframes.

## Indicators
- EMA 14 (fast)
- EMA 50 (slow)
- RSI 14
- ATR 14 (for SL/TP sizing)

## Trade timeframe
- Chart: 1 minute (1M)
- Suggested expirations (binary): 1–5 minutes depending on signal strength
- For spot/CFD: manage exits with TP/SL or a time-based exit (e.g., 5–15 minutes)

## Entry rules
Call (Long):
1. EMA14 > EMA50 (uptrend)
2. Price pulls back to (or slightly below) EMA14
3. RSI(14) > 40 and rising (momentum building)
4. Enter at the close of a bullish 1M candle that closes above EMA14 (or enter on next candle open)

Put (Short):
1. EMA14 < EMA50 (downtrend)
2. Price pulls back to (or slightly above) EMA14
3. RSI(14) < 60 and falling
4. Enter at the close of a bearish 1M candle that closes below EMA14 (or enter on next candle open)

## Exit rules
- Stop-loss: 1 × ATR(14)
- Take-profit: 1.5–2.0 × ATR(14) (adjust for instrument volatility)
- Alternative exits:
  - Close when EMA14 crosses EMA50 (trend change)
  - Close when RSI reaches an extreme and reverses (e.g., above 75 then starts falling for longs)
  - Time-based exit for binary trades: choose expiration 1–3 minutes for quick confirmations, or 3–5 minutes for stronger signals

## Money management
- Risk per trade: 0.5%–1.5% of account (recommended for 1M scalping due to noise)
- Max concurrent trades: 1–2
- Avoid overtrading — wait for clear setups

## Filters & Risk Controls
- Do not trade during major economic news or high-impact events
- Prefer times with reasonable liquidity for your instrument (avoid extremely thin sessions)
- Check spread/slippage — for 1M scalping high spread can wreck performance

## Notes on binary expirations
- Binary expirations should match your expected move horizon. If TP ~ 1.5×ATR and ATR(1M) suggests small moves, pick expiry accordingly (often 1–3 minutes).
- For fixed-return binary trades, reduce stake size or use stricter signal filters to improve edge.

## Backtesting / Implementation
- I included a companion Python backtest script (pandas-based) that:
  - loads OHLC CSV data,
  - computes EMA14, EMA50, RSI14, ATR14,
  - generates signals per the rules above,
  - simulates trades with ATR-based SL/TP,
  - outputs basic performance metrics and a trades CSV.

## Files added
- strategies/quotex_ema_rsi_1m.md — this document
- strategies/quotex_ema_rsi_1m.py — backtest script

Test thoroughly on historical 1M data and paper trade before using real capital.
