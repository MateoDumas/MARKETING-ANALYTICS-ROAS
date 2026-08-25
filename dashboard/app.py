"""
Dashboard — Marketing Analytics & Campaign Performance (Plotly Dash)
Filtros: fecha, canal, region, dispositivo
"""
import os, pandas as pd, numpy as np, plotly.express as px, plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output

BASE = os.path.join(os.path.dirname(__file__), "..")
PROC = os.path.join(BASE, "data", "processed")
RAW = os.path.join(BASE, "data", "raw")

master = pd.read_csv(os.path.join(PROC, "marketing_master.csv"), parse_dates=["date"])
kpi_ch = pd.read_csv(os.path.join(PROC, "kpi_channel.csv"))
kpi_camp = pd.read_csv(os.path.join(PROC, "kpi_campaign.csv"))
kpi_monthly = pd.read_csv(os.path.join(PROC, "kpi_monthly.csv"), parse_dates=["month"])

# For filters
master["date"] = pd.to_datetime(master["date"])
channels = sorted(master["channel"].unique())
regions = sorted(master["region"].dropna().unique())

COLORS = {"Google Ads":"#4285F4","Meta Ads":"#1877F2","TikTok Ads":"#FF0050","Email Marketing":"#34A853"}

app = Dash(__name__, suppress_callback_exceptions=True, title="Marketing Analytics — ROAS Dashboard")
server = app.server

def kpi_card(label, value, delta=None, good=True):
    color = "#166534" if good else "#991b1b"
    return html.Div(className="card", children=[
        html.Div(label, className="kpi-label"),
        html.Div(value, className="kpi-value"),
        html.Div(delta, style={"fontSize":"12px","color":color, "marginTop":"4px"}) if delta else html.Div()
    ])

app.layout = html.Div(style={"maxWidth":"1400px","margin":"0 auto","padding":"22px"}, children=[
    html.Div(style={"display":"flex","justifyContent":"space-between","alignItems":"center","marginBottom":"16px"}, children=[
        html.Div([
            html.H1("Marketing Analytics & Campaign Performance", style={"margin":"0","fontSize":"22px","fontWeight":"800"}),
            html.Div("Google Ads  ·  Meta Ads  ·  TikTok Ads  ·  Email Marketing  —  2024 (12 meses)", style={"color":"#6b7280","fontSize":"13px","marginTop":"4px"}),
        ]),
        html.Div([
            html.Span("ROAS benchmark 3.0x  ", style={"fontSize":"12px","background":"#fee2e2","padding":"4px 8px","borderRadius":"999px","color":"#991b1b","fontWeight":"700"}),
            html.Span(" Live", style={"fontSize":"12px","background":"#dcfce7","padding":"4px 8px","borderRadius":"999px","color":"#166534","fontWeight":"700","marginLeft":"6px"}),
        ])
    ]),

    # Filters
    html.Div(className="card", style={"display":"flex","gap":"16px","flexWrap":"wrap","alignItems":"center","marginBottom":"16px"}, children=[
        html.Div([html.Div("Rango de Fechas", className="kpi-label"), dcc.DatePickerRange(id="date-range", start_date=master["date"].min(), end_date=master["date"].max(), display_format="YYYY-MM-DD")], style={"minWidth":"280px"}),
        html.Div([html.Div("Canal", className="kpi-label"), dcc.Dropdown(id="channel-filter", options=[{"label":c,"value":c} for c in channels], value=channels, multi=True, style={"minWidth":"280px"})]),
        html.Div([html.Div("Región", className="kpi-label"), dcc.Dropdown(id="region-filter", options=[{"label":r,"value":r} for r in regions], value=regions, multi=True, style={"minWidth":"260px"})]),
    ]),

    # KPIs header (dynamic)
    html.Div(id="kpi-row", style={"display":"grid","gridTemplateColumns":"repeat(6,1fr)","gap":"12px","marginBottom":"16px"}),

    # Row 1: Spend/ Revenue / ROAS
    html.Div(style={"display":"grid","gridTemplateColumns":"1fr 1fr 1fr","gap":"12px","marginBottom":"12px"}, children=[
        html.Div(className="card", children=[html.Div("Spend by Channel", className="kpi-label"), dcc.Graph(id="fig-spend", config={"displayModeBar":False}),]),
        html.Div(className="card", children=[html.Div("Revenue by Channel", className="kpi-label"), dcc.Graph(id="fig-revenue", config={"displayModeBar":False}),]),
        html.Div(className="card", children=[html.Div("ROAS by Channel", className="kpi-label"), dcc.Graph(id="fig-roas", config={"displayModeBar":False}),]),
    ]),
    # Row 2: CVR + Campaign scatter
    html.Div(style={"display":"grid","gridTemplateColumns":"1fr 1.6fr","gap":"12px","marginBottom":"12px"}, children=[
        html.Div(className="card", children=[html.Div("Conversion Rate by Channel", className="kpi-label"), dcc.Graph(id="fig-cvr", config={"displayModeBar":False}),]),
        html.Div(className="card", children=[html.Div("Campaign Performance (ROAS vs Spend, size=Profit)", className="kpi-label"), dcc.Graph(id="fig-scatter", config={"displayModeBar":False}),]),
    ]),
    # Row 3: Monthly + Regional
    html.Div(style={"display":"grid","gridTemplateColumns":"1.7fr 1fr","gap":"12px","marginBottom":"12px"}, children=[
        html.Div(className="card", children=[html.Div("Monthly Trends — Spend / Revenue / ROAS", className="kpi-label"), dcc.Graph(id="fig-monthly", config={"displayModeBar":False}),]),
        html.Div(className="card", children=[html.Div("Performance by Region", className="kpi-label"), dcc.Graph(id="fig-region", config={"displayModeBar":False}),]),
    ]),
    # Campaign table
    html.Div(className="card", style={"marginBottom":"12px"}, children=[
        html.Div("Campaign Ranking — detalle", className="kpi-label", style={"marginBottom":"8px"}),
        html.Div(id="campaign-table")
    ]),
    html.Div("© 2024 Marketing Analytics Portfolio — Datos sintéticos 12 meses. Atribución last-click. ROAS = Revenue/Spend.", style={"textAlign":"center","color":"#9ca3af","fontSize":"11px","marginTop":"8px"})
])

def filtered_df(start, end, chs, regs):
    df = master[(master["date"] >= pd.to_datetime(start)) & (master["date"] <= pd.to_datetime(end))]
    if chs: df = df[df["channel"].isin(chs)]
    if regs: df = df[df["region"].isin(regs)]
    return df

@app.callback(
    Output("kpi-row","children"),
    Output("fig-spend","figure"),
    Output("fig-revenue","figure"),
    Output("fig-roas","figure"),
    Output("fig-cvr","figure"),
    Output("fig-scatter","figure"),
    Output("fig-monthly","figure"),
    Output("fig-region","figure"),
    Output("campaign-table","children"),
    Input("date-range","start_date"),
    Input("date-range","end_date"),
    Input("channel-filter","value"),
    Input("region-filter","value"),
)
def update(start, end, chs, regs):
    df = filtered_df(start, end, chs, regs)
    # KPIs
    total_spend = df["spend"].sum()
    total_rev = df["revenue"].sum()
    total_conv = int(df["conversions"].sum())
    roas = total_rev/total_spend if total_spend else 0
    cpa = total_spend/total_conv if total_conv else 0
    profit = total_rev - total_spend

    kpis = [
        kpi_card("Total Spend", f"${total_spend:,.0f}"),
        kpi_card("Revenue", f"${total_rev:,.0f}", f"Profit ${profit:,.0f}", good=profit>0),
        kpi_card("Conversions", f"{total_conv:,}"),
        kpi_card("CPA", f"${cpa:,.2f}", "✓ < $18" if cpa<18 else "⚠ > $18", good=cpa<18),
        kpi_card("ROAS", f"{roas:.2f}x", "✓ > 3.0" if roas>=3 else "✗ < 3.0", good=roas>=3),
        kpi_card("Profit", f"${profit:,.0f}", f"Margin {profit/total_rev:.1%}" if total_rev else "", good=profit>0),
    ]

    # Channel aggs on filtered df
    g = df.groupby("channel", as_index=False).agg(spend=("spend","sum"), revenue=("revenue","sum"), clicks=("clicks","sum"), conversions=("conversions","sum"), profit=("profit","sum"))
    g["roas"] = g["revenue"]/g["spend"]
    g["cvr"] = g["conversions"]/g["clicks"]
    g["cvr"] = g["cvr"].fillna(0)

    fig_spend = px.pie(g, names="channel", values="spend", hole=0.55, color="channel", color_discrete_map=COLORS)
    fig_spend.update_layout(margin=dict(t=10,b=10,l=10,r=10), height=260, showlegend=True, legend=dict(orientation="h", y=-0.1))
    fig_spend.update_traces(textposition="inside", textinfo="percent+label")

    fig_rev = px.bar(g.sort_values("revenue"), x="revenue", y="channel", orientation="h", color="channel", color_discrete_map=COLORS, text_auto=".2s")
    fig_rev.update_layout(margin=dict(t=10,b=10,l=10,r=10), height=260, showlegend=False, xaxis_title="Revenue ($)", yaxis_title="")

    fig_roas = px.bar(g.sort_values("roas"), x="roas", y="channel", orientation="h", color="channel", color_discrete_map=COLORS, text="roas")
    fig_roas.update_traces(texttemplate="%{x:.2f}x", textposition="outside")
    fig_roas.add_vline(x=3.0, line_dash="dash", line_color="red", annotation_text="Benchmark 3.0")
    fig_roas.add_vline(x=1.0, line_dash="dot", line_color="gray")
    fig_roas.update_layout(margin=dict(t=10,b=30,l=10,r=40), height=260, showlegend=False, xaxis_title="ROAS", yaxis_title="")

    fig_cvr = px.bar(g.sort_values("cvr"), x="cvr", y="channel", orientation="h", color="channel", color_discrete_map=COLORS, text="cvr")
    fig_cvr.update_traces(texttemplate="%{x:.2%}", textposition="outside")
    fig_cvr.update_layout(margin=dict(t=10,b=10,l=10,r=40), height=260, showlegend=False, xaxis_title="CVR", yaxis_title="", xaxis_tickformat=".1%")

    # Scatter campaign filtered
    camp_f = df.groupby(["campaign_id","channel","campaign_name"], as_index=False).agg(spend=("spend","sum"), revenue=("revenue","sum"), profit=("profit","sum"), conversions=("conversions","sum"), clicks=("clicks","sum"))
    camp_f["roas"] = camp_f["revenue"]/camp_f["spend"]
    camp_f["cvr"] = camp_f["conversions"]/camp_f["clicks"]
    fig_sc = px.scatter(camp_f, x="spend", y="roas", size="profit", color="channel", color_discrete_map=COLORS, hover_name="campaign_id", hover_data=["campaign_name","roas","spend","profit"], size_max=28, opacity=0.8)
    fig_sc.add_hline(y=3, line_dash="dash", line_color="red")
    fig_sc.add_hline(y=1, line_dash="dot", line_color="gray")
    fig_sc.update_layout(margin=dict(t=10,b=30,l=40,r=10), height=320, xaxis_title="Spend ($)", yaxis_title="ROAS")

    # Monthly
    df["month"] = df["date"].dt.to_period("M").astype(str)
    mg = df.groupby("month", as_index=False).agg(spend=("spend","sum"), revenue=("revenue","sum"), conversions=("conversions","sum"))
    mg["roas"] = mg["revenue"]/mg["spend"]
    mg = mg.sort_values("month")
    fig_m = go.Figure()
    fig_m.add_trace(go.Scatter(x=mg["month"], y=mg["spend"], name="Spend", mode="lines+markers", line=dict(color="#6b7280")))
    fig_m.add_trace(go.Scatter(x=mg["month"], y=mg["revenue"], name="Revenue", mode="lines+markers", line=dict(color="#34A853")))
    fig_m.add_trace(go.Scatter(x=mg["month"], y=mg["roas"], name="ROAS", mode="lines+markers", line=dict(color="#E53935", dash="dash"), yaxis="y2"))
    fig_m.update_layout(margin=dict(t=10,b=30,l=40,r=40), height=300, legend=dict(orientation="h", y=1.05), yaxis=dict(title="Spend / Revenue ($)"), yaxis2=dict(title="ROAS", overlaying="y", side="right"), xaxis_tickangle=-30)

    # Region
    rg = df.groupby("region", as_index=False).agg(spend=("spend","sum"), revenue=("revenue","sum"), conversions=("conversions","sum"))
    rg["roas"] = rg["revenue"]/rg["spend"]
    fig_r = px.bar(rg.sort_values("spend"), x="spend", y="region", orientation="h", color="roas", color_continuous_scale="RdYlGn", range_color=[0, max(3, rg["roas"].max())], text_auto=".2s")
    fig_r.update_layout(margin=dict(t=10,b=10,l=10,r=10), height=300, coloraxis_colorbar=dict(title="ROAS"), xaxis_title="Spend ($)", yaxis_title="")

    # Table top campaigns
    camp_table_df = camp_f.sort_values("roas", ascending=False).head(12).copy()
    camp_table_df["roas"] = camp_table_df["roas"].round(2)
    camp_table_df["spend"] = camp_table_df["spend"].round(0)
    camp_table_df["profit"] = camp_table_df["profit"].round(0)
    # decision
    def decide(r):
        if r["roas"]>=4 and r["spend"]>2000: return "Scale"
        if r["roas"]>=2: return "Optimize"
        if r["roas"]>=1.2: return "Monitor"
        return "Stop"
    camp_table_df["decision"] = camp_table_df.apply(decide, axis=1)
    header = html.Tr([html.Th(c, style={"textAlign":"left","padding":"6px","borderBottom":"1px solid #e5e7eb","fontSize":"11px","color":"#6b7280"}) for c in ["Campaign","Channel","Spend","Revenue","ROAS","Profit","Decisión"]])
    rows=[]
    for _, r in camp_table_df.iterrows():
        badge = {"Scale":"badge-green","Optimize":"badge-amber","Monitor":"badge-amber","Stop":"badge-red"}[r["decision"]]
        rows.append(html.Tr([
            html.Td([html.Div(r["campaign_id"], style={"fontWeight":"700","fontSize":"12px"}), html.Div(r["campaign_name"][:28], style={"fontSize":"11px","color":"#6b7280"})], style={"padding":"6px"}),
            html.Td(r["channel"], style={"padding":"6px","fontSize":"12px"}),
            html.Td(f"${r['spend']:,.0f}", style={"padding":"6px","fontSize":"12px"}),
            html.Td(f"${r['revenue']:,.0f}", style={"padding":"6px","fontSize":"12px"}),
            html.Td(f"{r['roas']:.2f}x", style={"padding":"6px","fontSize":"12px","fontWeight":"700"}),
            html.Td(f"${r['profit']:,.0f}", style={"padding":"6px","fontSize":"12px"}),
            html.Td(html.Span(r["decision"], className=f"badge {badge}"), style={"padding":"6px"}),
        ]))
    table = html.Table([html.Thead(header), html.Tbody(rows)], style={"width":"100%","borderCollapse":"collapse"})

    return kpis, fig_spend, fig_rev, fig_roas, fig_cvr, fig_sc, fig_m, fig_r, table

if __name__ == "__main__":
    print("Dashboard en http://127.0.0.1:8050")
    app.run(debug=True, port=8050)
