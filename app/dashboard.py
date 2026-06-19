
"""
Aged Care Demand Forecasting - Plotly Dash Dashboard
Run with: python app/dashboard.py
Then open: http://localhost:8050
"""
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from dash import Dash, dcc, html, Input, Output, dash_table
import dash_bootstrap_components as dbc
from pathlib import Path

BASE  = Path(__file__).parent.parent
PROC  = BASE / "data" / "processed"

master   = pd.read_csv(PROC / "master_with_predictions.csv", dtype={"sa2_code": str})
proj_df  = pd.read_csv(PROC / "demand_projections_sa2.csv",  dtype={"sa2_code": str})
topic_df = pd.read_csv(PROC / "topic_sentiment.csv")
pop_df   = pd.read_csv(PROC / "abs_population_projections.csv", dtype={"sa2_code": str})
features_df = pd.read_csv(PROC / "master_features.csv", dtype={"sa2_code": str})

master = master.merge(
    proj_df[["sa2_code","proj_recipients_2031","proj_recipients_2041","proj_growth_2031"]],
    on="sa2_code", how="left"
)
master = master.merge(
    pop_df[["sa2_code","pop_70plus_2031","pop_70plus_2041"]],
    on="sa2_code", how="left", suffixes=("","_p")
)
for col in ["pop_70plus_2031","pop_70plus_2041"]:
    if col+"_p" in master.columns:
        master[col] = master[col].combine_first(master[col+"_p"])
        master = master.drop(columns=[col+"_p"])

for col in ["service_gap_score","growth_rate_70plus_2031","irsd_score","remoteness_cat"]:
    if col not in master.columns or master[col].isna().all():
        master = master.merge(features_df[["sa2_code", col]], on="sa2_code", how="left", suffixes=("","_f"))
        if col+"_f" in master.columns:
            master[col] = master[col].combine_first(master[col+"_f"])
            master = master.drop(columns=[col+"_f"])

RISK_COLORS = {"Low": "#55A868", "Medium": "#DD8452", "High": "#C44E52"}
STATES = sorted([s for s in master["state"].dropna().unique() if s != "OT"])

app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY], title="Aged Care Demand Forecasting")

app.layout = dbc.Container([
    dbc.Row(dbc.Col(html.Div([
        html.H2("Aged Care Demand Forecasting Dashboard", className="text-white mb-1"),
        html.P("Australian Public Sector | SA2 Regional Analysis | 2026", className="text-white-50 mb-0")
    ], className="p-3", style={"background":"#2C3E50","borderRadius":"8px"}))),
    html.Hr(),
    dbc.Row([
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H4(f"{len(master):,}", className="card-title text-primary"),
            html.P("SA2 Regions Analysed", className="card-text text-muted")
        ]), className="shadow-sm text-center"), width=3),
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H4(str((master["predicted_risk_label"]=="High").sum()), className="card-title text-danger"),
            html.P("High Risk SA2s", className="card-text text-muted")
        ]), className="shadow-sm text-center"), width=3),
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H4(f"{master['pop_70plus_2031'].sum():,.0f}", className="card-title text-warning"),
            html.P("Projected 70+ Pop (2031)", className="card-text text-muted")
        ]), className="shadow-sm text-center"), width=3),
        dbc.Col(dbc.Card(dbc.CardBody([
            html.H4(f"{master['proj_recipients_2031'].sum():,.0f}", className="card-title text-info"),
            html.P("Projected Recipients (2031)", className="card-text text-muted")
        ]), className="shadow-sm text-center"), width=3),
    ], className="my-3"),
    html.Hr(),
    dbc.Row([
        dbc.Col([
            html.Label("Filter by State:"),
            dcc.Dropdown(id="state-filter",
                options=[{"label": s, "value": s} for s in STATES],
                value=None, placeholder="All states", clearable=True)
        ], width=4),
        dbc.Col([
            html.Label("Filter by Risk Level:"),
            dcc.Dropdown(id="risk-filter",
                options=[{"label": r, "value": r} for r in ["High","Medium","Low"]],
                value=None, placeholder="All risk levels", clearable=True)
        ], width=4),
    ], className="mb-3"),
    dbc.Row([
        dbc.Col(dcc.Graph(id="risk-bar"), width=6),
        dbc.Col(dcc.Graph(id="projection-bar"), width=6),
    ]),
    dbc.Row([
        dbc.Col(dcc.Graph(id="scatter-gap"), width=6),
        dbc.Col(dcc.Graph(id="sentiment-bar"), width=6),
    ]),
    html.Hr(),
    html.H5("SA2 Region Detail Table", className="mt-3"),
    dash_table.DataTable(
        id="sa2-table",
        columns=[
            {"name": "SA2 Name",    "id": "sa2_name"},
            {"name": "State",       "id": "state"},
            {"name": "Risk Label",  "id": "predicted_risk_label"},
            {"name": "P(High)",     "id": "prob_high",              "type": "numeric", "format": {"specifier": ".3f"}},
            {"name": "Recipients",  "id": "total_recipients",       "type": "numeric", "format": {"specifier": ","}},
            {"name": "Proj 2031",   "id": "proj_recipients_2031",   "type": "numeric", "format": {"specifier": ","}},
            {"name": "Growth Rate", "id": "growth_rate_70plus_2031","type": "numeric", "format": {"specifier": ".2%"}},
            {"name": "IRSD Score",  "id": "irsd_score",             "type": "numeric", "format": {"specifier": ".0f"}},
            {"name": "Remoteness",  "id": "remoteness_cat",         "type": "numeric"},
        ],
        page_size=15, sort_action="native", filter_action="native",
        style_table={"overflowX": "auto"},
        style_cell={"fontSize": "12px", "padding": "4px"},
        style_data_conditional=[
            {"if": {"filter_query": '{predicted_risk_label} = "High"'}, "backgroundColor": "#fdecea", "color": "#C44E52"},
            {"if": {"filter_query": '{predicted_risk_label} = "Medium"'}, "backgroundColor": "#fff3e0"},
        ],
    ),
], fluid=True)

def filter_data(state, risk):
    df = master.copy()
    if state: df = df[df["state"] == state]
    if risk:  df = df[df["predicted_risk_label"] == risk]
    return df

@app.callback(
    Output("risk-bar","figure"), Output("projection-bar","figure"),
    Output("scatter-gap","figure"), Output("sa2-table","data"),
    Input("state-filter","value"), Input("risk-filter","value")
)
def update_all(state, risk):
    df = filter_data(state, risk)
    rc = df["predicted_risk_label"].value_counts().reindex(["High","Medium","Low"]).fillna(0)
    fig1 = go.Figure(go.Bar(x=rc.index, y=rc.values,
        marker_color=[RISK_COLORS[l] for l in rc.index], text=rc.values, textposition="outside"))
    fig1.update_layout(title="Demand Risk Distribution", template="plotly_white",
                       showlegend=False, yaxis_title="SA2 count")

    years   = ["2024/25","2031","2041"]
    totals  = [df["total_recipients"].sum(), df["proj_recipients_2031"].sum(), df["proj_recipients_2041"].sum()]
    fig2 = go.Figure(go.Bar(x=years, y=totals,
        marker_color=["#4C72B0","#DD8452","#C44E52"],
        text=[f"{v:,.0f}" for v in totals], textposition="outside"))
    fig2.update_layout(title="Recipient Demand Projection", template="plotly_white", yaxis_title="Total recipients")

    fig3 = px.scatter(
        df.dropna(subset=["service_gap_score","growth_rate_70plus_2031"]),
        x="service_gap_score", y="growth_rate_70plus_2031",
        color="predicted_risk_label", color_discrete_map=RISK_COLORS,
        hover_name="sa2_name", size="total_recipients", size_max=20, opacity=0.7,
        labels={"service_gap_score":"Service Gap Score","growth_rate_70plus_2031":"70+ Growth Rate"},
        title="Service Gap vs Population Growth"
    )
    fig3.update_layout(template="plotly_white")

    tbl_cols = ["sa2_name","state","predicted_risk_label","prob_high","total_recipients",
                "proj_recipients_2031","growth_rate_70plus_2031","irsd_score","remoteness_cat"]
    tbl_data = df[tbl_cols].fillna("").to_dict("records")
    return fig1, fig2, fig3, tbl_data

@app.callback(Output("sentiment-bar","figure"), Input("state-filter","value"))
def update_sentiment(_):
    ys = topic_df.groupby("year")["vader_compound"].mean().reset_index()
    fig = go.Figure(go.Bar(x=ys["year"], y=ys["vader_compound"],
        marker_color=["#C44E52" if v < 0 else "#55A868" for v in ys["vader_compound"]]))
    fig.update_layout(title="Policy Sentiment Trend (VADER)", template="plotly_white",
                      xaxis_title="Year", yaxis_title="Compound Score")
    return fig

if __name__ == "__main__":
    app.run(debug=True, port=8050)
