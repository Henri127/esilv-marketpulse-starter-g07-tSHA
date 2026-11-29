from dash import Dash, dcc, html
import plotly.graph_objects as go

from main import build_market_snapshot


app = Dash(__name__)


snapshot = build_market_snapshot()


provider = snapshot["provider"]
lookback = snapshot["lookback"]
interval = snapshot["interval"]


instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]

instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]


instrument_base_100 = snapshot["instrument_base_100"]
benchmark_base_100 = snapshot["benchmark_base_100"]





figure = go.Figure()


figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in instrument_base_100],
        y=[row["value"] for row in instrument_base_100],
        mode="lines",
        name=instrument["ticker"],
    )
)


figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in benchmark_base_100],
        y=[row["value"] for row in benchmark_base_100],
        mode="lines",
        name=benchmark["ticker"],
    )
)


figure.update_layout(
    title="Base 100 - Instrument vs Benchmark",
    xaxis_title="Date",
    yaxis_title="Base 100 value",
    
)


context = html.Div([
    html.H2("Market configuration"),

    html.P(f"Provider: {provider}"),

    html.P(
        f"Instrument: {instrument['ticker']} - "
        f"{instrument['name']}"
    ),

    html.P(
        f"Benchmark: {benchmark['ticker']} - "
        f"{benchmark['name']}"
    ),

    html.P(f"Lookback: {lookback}"),
    html.P(f"Interval: {interval}"),
])

performance = html.Div([
    html.H2("Performance indicators"),

    html.P(
        f"Instrument return: {instrument_return:+.2f}%"
    ),

    html.P(
        f"Benchmark return: {benchmark_return:+.2f}%"
    ),

    html.P(
        f"Relative performance: "
        f"{relative_performance:+.2f} percentage points"
    ),
])



app.layout = html.Div(
    [
        html.H1("MarketPulse"),
        context,
        performance,
        dcc.Graph(figure=figure),
    ]
)

if __name__ == "__main__":
    app.run(debug=False)