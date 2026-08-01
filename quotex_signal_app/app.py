from flask import Flask, request, jsonify
import pandas as pd
from utils import add_candle, compute_signal, reset_store

app = Flask(__name__)

# In-memory store of candles (list of dicts). Each candle: {"timestamp", "open", "high", "low", "close", "volume"}
CANDLES = []
MAX_CANDLES = 5000  # keep recent history

@app.route('/health')
def health():
    return jsonify({"status": "ok", "candles": len(CANDLES)})

@app.route('/reset', methods=['POST'])
def reset():
    reset_store(CANDLES)
    return jsonify({"status": "reset"})

@app.route('/tick', methods=['POST'])
def tick():
    """Accept a 1-minute candle as JSON and append to the store.
    Expected JSON keys: timestamp, open, high, low, close, volume
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "missing json body"}), 400
    required = ["timestamp", "open", "high", "low", "close", "volume"]
    for k in required:
        if k not in data:
            return jsonify({"error": f"missing field {k}"}), 400
    add_candle(CANDLES, data, MAX_CANDLES)
    return jsonify({"status": "ok", "candles": len(CANDLES)})

@app.route('/signal', methods=['GET'])
def signal():
    """Return the current signal computed from stored candles.
    Response: {signal: "CALL"|"PUT"|"NONE", reason: str, indicators: {...}}
    """
    if len(CANDLES) < 60:
        return jsonify({"signal": "NONE", "reason": "insufficient data (need >= 60 1M candles)"})
    df = pd.DataFrame(CANDLES)
    sig, info = compute_signal(df)
    return jsonify({"signal": sig, "reason": info.get("reason",""), "indicators": info})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
