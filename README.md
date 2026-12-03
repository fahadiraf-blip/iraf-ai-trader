# IRAF AI TRADER — v0.1

Personal-first, SaaS-ready research and paper-trading foundation for XAU/USD.

**Safety:** this version is simulation-only. It does not connect to a broker, place live orders, or promise returns.

## What is included
- FastAPI backend
- SQLite for zero-setup local development (PostgreSQL can be configured later)
- Explicit paper portfolio and trade journal
- Simple moving-average baseline signal (research baseline only, not a recommendation)
- Risk checks: max position size and daily loss limit
- Health and status endpoints

## Run locally
Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API docs.

## First endpoints
- `GET /health`
- `GET /api/v1/status`
- `GET /api/v1/paper/portfolio`
- `GET /api/v1/paper/trades`

## Important limitations
- No live market-data feed yet. Prices must not be invented or treated as live.
- The baseline signal is intentionally minimal and is not validated for profitability.
- No live execution, leverage, broker credentials, or customer accounts.
- Do not use this scaffold for real-money trading.

## Next milestone
Connect a documented historical XAU/USD dataset, normalize timestamps/prices, then build a backtest with spread, fees, slippage, and out-of-sample evaluation before any forward paper trading.
