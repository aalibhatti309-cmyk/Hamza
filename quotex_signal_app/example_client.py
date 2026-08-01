from time import sleep
import requests

# Example: send candles to the local app
# Candle format: {timestamp, open, high, low, close, volume}

EXAMPLE_CANDLES = [
    {"timestamp": 1, "open": 1.1000, "high": 1.1005, "low": 1.0995, "close": 1.1002, "volume": 100},
    {"timestamp": 2, "open": 1.1002, "high": 1.1008, "low": 1.1000, "close": 1.1006, "volume": 120},
    # ... add many rows or load from CSV for testing
]

API = 'http://localhost:5000'

if __name__ == '__main__':
    for c in EXAMPLE_CANDLES:
        r = requests.post(API + '/tick', json=c)
        print(r.json())
        sleep(0.1)
    print('requesting signal...')
    r = requests.get(API + '/signal')
    print(r.json())
