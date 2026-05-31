import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


def price_chart(df: pd.DataFrame, name: str) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["Close"],
        mode="lines",
        name="Fechamento",
        line=dict(width=2),
    ))
    fig.update_layout(
        title=f"Preço de Fechamento — {name} (2026)",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        hovermode="x unified",
        template="plotly_dark",
    )
    return fig


def volume_chart(df: pd.DataFrame, name: str) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df.index,
        y=df["Volume"],
        name="Volume",
        marker_color="steelblue",
    ))
    fig.update_layout(
        title=f"Volume Negociado — {name} (2026)",
        xaxis_title="Data",
        yaxis_title="Volume",
        template="plotly_dark",
    )
    return fig


def comparison_chart(all_close: pd.DataFrame) -> go.Figure:
    returns = (all_close / all_close.iloc[0] - 1) * 100
    fig = px.line(
        returns,
        title="Retorno Acumulado % em 2026",
        labels={"value": "Retorno (%)", "index": "Data", "variable": "Ação"},
        template="plotly_dark",
    )
    fig.update_layout(hovermode="x unified")
    fig.add_hline(y=0, line_dash="dot", line_color="gray")
    return fig
