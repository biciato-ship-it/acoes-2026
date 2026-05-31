import numpy as np
import streamlit as st

from data import TICKERS, get_data, get_all_close
from charts import price_chart, volume_chart, comparison_chart

st.set_page_config(page_title="Ações 2026", layout="wide", page_icon="📈")
st.title("📈 Análise de Ações 2026")
st.caption("Petrobras (PETR4) · Itaú (ITUB4) · Vale (VALE3) — dados via Yahoo Finance")

tab_names = list(TICKERS.keys()) + ["Comparativo"]
tabs = st.tabs(tab_names)

for i, (name, ticker) in enumerate(TICKERS.items()):
    with tabs[i]:
        df = get_data(ticker)

        if df.empty:
            st.warning(f"Sem dados disponíveis para {name} ({ticker}) em 2026.")
            continue

        close = df["Close"]
        ytd = float((close.iloc[-1] / close.iloc[0] - 1) * 100)
        volatility = float(close.pct_change().std() * np.sqrt(252) * 100)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Preço Atual", f"R$ {close.iloc[-1]:.2f}")
        col2.metric("Variação no Ano (YTD)", f"{ytd:+.2f}%")
        col3.metric("Mínimo 2026", f"R$ {close.min():.2f}")
        col4.metric("Máximo 2026", f"R$ {close.max():.2f}")

        st.plotly_chart(price_chart(df, name), use_container_width=True)

        with st.expander("Volume negociado"):
            st.plotly_chart(volume_chart(df, name), use_container_width=True)

        st.caption(f"Volatilidade anualizada: {volatility:.1f}%")

with tabs[-1]:
    all_close = get_all_close()

    if all_close.empty:
        st.warning("Sem dados para o comparativo.")
    else:
        st.plotly_chart(comparison_chart(all_close), use_container_width=True)

        st.subheader("Resumo")
        summary = {}
        for name in all_close.columns:
            s = all_close[name].dropna()
            ytd = float((s.iloc[-1] / s.iloc[0] - 1) * 100)
            vol = float(s.pct_change().std() * np.sqrt(252) * 100)
            summary[name] = {
                "Preço Atual (R$)": round(float(s.iloc[-1]), 2),
                "Retorno YTD (%)": round(ytd, 2),
                "Mín 2026 (R$)": round(float(s.min()), 2),
                "Máx 2026 (R$)": round(float(s.max()), 2),
                "Volatilidade Anualizada (%)": round(vol, 1),
            }
        import pandas as pd
        st.dataframe(pd.DataFrame(summary).T, use_container_width=True)
