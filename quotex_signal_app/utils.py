import pandas as pd
import numpy as np

# Helpers to manage in-memory candle store

def add_candle(store, candle, max_len=5000):
    # Ensure numeric types
    c = {
        "timestamp": candle["timestamp"],
        "open": float(candle["open"]),
        "high": float(candle["high"]),
        "low": float(candle["low"]),
        "close": float(candle["close"]),
        "volume": float(candle.get("volume", 0)),
    }
    store.append(c)
    if len(store) > max_len:
        del store[0:len(store)-max_len]


def reset_store(store):
    store.clear()

# Technical indicators (pandas)

def ema(series, span):
    return series.ewm(span=span, adjust=False).mean()


def rsi(series, period=14):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -1 * delta.clip(upper=0)
    avg_gain = gain.rolling(window=period, min_periods=period).mean()
    avg_loss = loss.rolling(window=period, min_periods=period).mean()
    rs = avg_gain / (avg_loss.replace(0, np.nan))
    rsi_series = 100 - (100 / (1 + rs))
    return rsi_series


def atr(df, period=14):
    high = df['high']
    low = df['low']
    close = df['close']
    prev_close = close.shift(1)
    tr1 = high - low
    tr2 = (high - prev_close).abs()
    tr3 = (low - prev_close).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    return tr.rolling(window=period, min_periods=period).mean()


def compute_indicators(df):
    df = df.copy()
    df['ema14'] = ema(df['close'], 14)
    df['ema50'] = ema(df['close'], 50)
    df['rsi14'] = rsi(df['close'], 14)
    df['atr14'] = atr(df, 14)
    return df


def compute_signal(df):
    """Compute a simple CALL/PUT/NONE signal using the EMA+RSI rules.
    Returns: (signal_str, info_dict)
    info contains last indicators and reason.
    """
    df2 = compute_indicators(df)
    last = df2.iloc[-1]
    prev = df2.iloc[-2]

    ema14 = last['ema14']
    ema50 = last['ema50']
    rsi = last['rsi14']
    atrv = last['atr14']
    close = last['close']
    prev_close = prev['close']

    info = {
        'ema14': float(ema14) if not np.isnan(ema14) else None,
        'ema50': float(ema50) if not np.isnan(ema50) else None,
        'rsi14': float(rsi) if not np.isnan(rsi) else None,
        'atr14': float(atrv) if not np.isnan(atrv) else None,
        'close': float(close),
    }

    # basic checks
    if np.isnan(ema14) or np.isnan(ema50) or np.isnan(rsi):
        return "NONE", {**info, "reason": "indicators not ready"}

    # Trend
    uptrend = ema14 > ema50
    downtrend = ema14 < ema50

    # Entry conditions per doc:
    # CALL: EMA14 > EMA50, price pulled to EMA14 (close near EMA14), RSI>40 and rising, bullish candle close>prev
    # PUT: EMA14 < EMA50, price pulled to EMA14, RSI<60 and falling, bearish candle

    # proximity to EMA14: within 0.5 * ATR
    prox = 0.5 * atrv if not np.isnan(atrv) else 0
    near_ema14 = abs(close - ema14) <= prox

    rsi_rising = rsi > df2['rsi14'].iloc[-2] if not np.isnan(df2['rsi14'].iloc[-2]) else False
    rsi_falling = rsi < df2['rsi14'].iloc[-2] if not np.isnan(df2['rsi14'].iloc[-2]) else False

    # bullish / bearish candle
    bullish = close > prev_close
    bearish = close < prev_close

    # Signals
    if uptrend and near_ema14 and (rsi > 40) and rsi_rising and bullish:
        return "CALL", {**info, "reason": "uptrend + pullback to EMA14 + RSI rising"}
    if downtrend and near_ema14 and (rsi < 60) and rsi_falling and bearish:
        return "PUT", {**info, "reason": "downtrend + pullback to EMA14 + RSI falling"}

    return "NONE", {**info, "reason": "no valid setup"}
