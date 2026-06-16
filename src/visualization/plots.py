"""Funciones de visualización del histórico, evaluación y predicción."""

import plotly.graph_objects as go


def build_historical_chart(df):
    """Construye gráfico histórico del cierre del NASDAQ Composite."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df["Date"], y=df["Close"], mode="lines", name="Close"))
    fig.update_layout(title="Histórico NASDAQ Composite (^IXIC)", xaxis_title="Fecha", yaxis_title="Cierre")
    return fig
