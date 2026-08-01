# Quotex Signal App

This is a minimal Quotex signal web app that implements the EMA14/EMA50 + RSI14 + ATR14 1M strategy and provides realtime signals via a simple HTTP API.

Structure
- app.py — Flask application and API endpoints
- utils.py — indicator computations and signal logic
- example_client.py — sends sample ticks to the app for testing
- requirements.txt — Python dependencies
- README.md — this file

High-level behavior
- The app receives 1-minute OHLCV "ticks" (one candle per minute) via POST /tick and stores them in memory.
- GET /signal returns the current trade recommendation (CALL / PUT / NONE) based on the latest data.

Notes
- This is a starting point. For production use, add persistent storage, authentication, rate-limiting, TLS, and a way to feed live market data.
