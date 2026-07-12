# Trading Dashboard

One-stop dashboard for monitoring global markets and macro conditions without tab-switching.

## Why This Exists

Tired of bouncing between FRED, Yahoo Finance, and financial news sites to check macro conditions and market movements? This dashboard consolidates the key indicators you actually watch: U.S. GDP and inflation trends, major stock indices (S&P 500, NASDAQ, Dow, DAX, FTSE 100, etc.), and commodity prices (oil, gold, wheat, corn) all in one place.

## What You Get

Open the dashboard and see three sections:
1. **Macroeconomic Indicators** - Time-series charts for GDP growth (annual %), inflation (monthly %), and unemployment rate with current values displayed
2. **World Indices** - Performance comparison chart for 8 major indices (S&P 500, Dow, NASDAQ, FTSE 100, DAX, CAC 40, Nikkei 225, Hang Seng) plus a table showing latest values and daily % change
3. **Commodities** - Performance chart for 6 key commodities (gold, silver, crude oil, natural gas, corn, wheat) with daily change table

Data updates on dashboard load and via manual refresh button.

## Gotchas

- **FRED API Key required** - Set `FRED_API_KEY` environment variable (get free key from https://fredaccount.stlouisfed.org/login/secure/)
- **yfinance rate limits** - Frequent refreshes may hit limits; data collection is throttled
- **Data staleness** - JSON files only update when `collect_data.py` runs; no real-time streaming
- **Historical only** - Macro data lags by weeks; indices/commodities are delayed by 15-20 minutes (per Yahoo Finance)

## Status

**Dormant** - Use for reference or personal exploration only. Not actively maintained.

## Tech Stack

- **Frontend**: Dash, Plotly, Bootstrap 5 | **Backend**: Flask | **Data**: yfinance, FRED API, Pandas | **Python**: 3.8+

## How to Run

```bash
pip install -r requirements.txt
export FRED_API_KEY="your_key_here"  # or set in .env
python app.py
```

Dashboard at `http://127.0.0.1:8050`

## Files

- `app.py` - Main Dash app with layout and callbacks
- `collect_data.py` - Data collection script
- `data/` - JSON files (macro indicators, indices, commodities)
- `requirements.txt` - Dependencies

## Screenshots

_TODO (Patrik): add screenshots here._
