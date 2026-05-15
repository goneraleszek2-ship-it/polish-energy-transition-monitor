"""Dashboard transformacji energetycznej Polski – Dash."""
import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px
import plotly.io as pio
from pathlib import Path

# --- Styl Biecek ---
template_biecek = pio.templates["plotly_white"]
template_biecek.layout.update(
    font=dict(family="Lato, Montserrat, sans-serif", size=14, color="#333333"),
    title=dict(x=0.05, xanchor="left", font=dict(size=20)),
    xaxis=dict(showgrid=True, gridcolor="#f0f0f0", zeroline=False),
    yaxis=dict(showgrid=True, gridcolor="#f0f0f0", zeroline=False),
    plot_bgcolor="white",
    paper_bgcolor="white",
    margin=dict(t=60, b=40, l=60, r=20),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    colorway=["#66c2a5", "#fc8d62", "#8da0cb", "#e78ac3", "#a6d854", "#ffd92f", "#e5c494"]
)
pio.templates["biecek"] = template_biecek

def load_data():
    all_files = sorted(Path("data/processed").glob("*.csv"))
    if not all_files:
        return pd.DataFrame(columns=["timestamp"])
    dfs = [pd.read_csv(f, index_col=0, parse_dates=True) for f in all_files]
    return pd.concat(dfs).sort_index()

df = load_data()

app = dash.Dash(__name__, title="Polska Energetyka")
app.layout = html.Div([
    html.H1("⚡ Monitor Transformacji Energetycznej Polski",
            style={"textAlign": "center", "marginBottom": 30}),
    dcc.Tabs(id="tabs", value="tab-structure", children=[
        dcc.Tab(label="Struktura mocy", value="tab-structure"),
        dcc.Tab(label="Udział OZE", value="tab-oze"),
        dcc.Tab(label="O projekcie", value="tab-about"),
    ]),
    html.Div(id="tabs-content"),
    html.Footer("Dane z publicznych API (PSE, ENTSO-E). Aktualizowane codziennie.",
                style={"textAlign": "center", "marginTop": 40, "color": "gray"})
])

@app.callback(
    Output("tabs-content", "children"),
    Input("tabs", "value")
)
def render_content(tab):
    if df.empty:
        return html.Div("Brak danych – uruchom ETL.")
    if tab == "tab-structure":
        daily = df.resample("D").mean()
        fig = px.area(daily, x=daily.index, y=daily.columns,
                      title="Średnia moc dobowa (MW)", template="biecek")
        return dcc.Graph(figure=fig)
    elif tab == "tab-oze":
        oze_cols = ["wind", "solar", "biomass", "hydro"]
        if all(col in df.columns for col in oze_cols):
            df_plot = df.copy()
            df_plot["oze"] = df_plot[oze_cols].sum(axis=1)
            df_plot["total"] = df_plot[df_plot.columns.difference(["oze"])].sum(axis=1)
            df_plot["oze_share"] = df_plot["oze"] / df_plot["total"] * 100
            daily_share = df_plot["oze_share"].resample("D").mean()
            fig = px.line(daily_share, title="Udział OZE (%)", template="biecek")
            return dcc.Graph(figure=fig)
        return html.Div("Brak danych o źródłach OZE.")
    elif tab == "tab-about":
        return html.Div([
            html.H3("O projekcie"),
            html.P("Projekt edukacyjny w duchu DataOps. Kod źródłowy na GitHubie."),
            html.P("Źródła danych: PSE, ENTSO-E."),
            html.P("Szablon wizualizacji inspirowany pracami prof. Przemysława Biecka.")
        ])

if __name__ == "__main__":
    app.run_server(debug=False, host="0.0.0.0", port=8050)
