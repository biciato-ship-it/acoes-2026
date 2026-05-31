# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

`acoes-2026` is a Streamlit dashboard for analyzing Brazilian stock market data (B3) for 2026. It tracks Petrobras (PETR4), Itaú (ITUB4), and Vale (VALE3), fetching OHLCV data from Yahoo Finance via `yfinance`.

## Running the App

```powershell
cd acoes-2026
pip install -r requirements.txt
streamlit run app.py
```

## Architecture

The project is split into three modules:

- **`data.py`** — defines `TICKERS` (name → Yahoo Finance ticker), `START_DATE`, and two cached data-fetching functions. `get_data(ticker)` is cached with `@st.cache_data(ttl=3600)`. To add a new stock, add it to `TICKERS` here.
- **`charts.py`** — pure Plotly chart builders (`price_chart`, `volume_chart`, `comparison_chart`). All charts use `template="plotly_dark"`. No Streamlit imports.
- **`app.py`** — Streamlit entry point. Renders one tab per ticker plus a "Comparativo" tab. Computes YTD return and annualized volatility (`std * sqrt(252)`) inline.

## Key Details

- Tickers use the `.SA` suffix (B3 suffix for Yahoo Finance, e.g., `PETR4.SA`).
- `yfinance` sometimes returns MultiIndex columns; `data.py` flattens them with `df.columns.get_level_values(0)`.
- All prices are displayed in BRL (R$).
- Data is cached for 1 hour per ticker; restart the app or call `st.cache_data.clear()` to force a refresh.
