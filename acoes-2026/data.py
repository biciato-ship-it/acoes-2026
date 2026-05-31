import pandas as pd
import yfinance as yf
import streamlit as st

TICKERS = {
    "Petrobras": "PETR4.SA",
    "Itaú": "ITUB4.SA",
    "Vale": "VALE3.SA",
}

START_DATE = "2026-01-01"


@st.cache_data(ttl=3600)
def get_data(ticker: str) -> pd.DataFrame:
    df = yf.download(ticker, start=START_DATE, progress=False, auto_adjust=True)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    return df


def get_all_close() -> pd.DataFrame:
    frames = {}
    for name, ticker in TICKERS.items():
        df = get_data(ticker)
        if not df.empty:
            frames[name] = df["Close"]
    return pd.DataFrame(frames)
