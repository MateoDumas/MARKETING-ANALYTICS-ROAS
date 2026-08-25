"""
processing.py — Pipeline de Data Processing
Aplica pandas/numpy: cleaning, transformation, merge, groupby, pivot_table
Genera marketing_master.csv + agregados por canal/campana/mes
"""
import os, numpy as np, pandas as pd

RAW = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
PROC = os.path.join(os.path.dirname(__file__), "..", "data", "processed")
os.makedirs(PROC, exist_ok=True)

def load():
    camps = pd.read_csv(os.path.join(RAW,"campaigns.csv"), parse_dates=["start_date","end_date"])
    spend = pd.read_csv(os.path.join(RAW,"ad_spend.csv"), parse_dates=["date"])
    traffic = pd.read_csv(os.path.join(RAW,"traffic.csv"), parse_dates=["date"])
    conv = pd.read_csv(os.path.join(RAW,"conversions.csv"), parse_dates=["date"])
    cust = pd.read_csv(os.path.join(RAW,"customers.csv"), parse_dates=["acquisition_date"])
    rev = pd.read_csv(os.path.join(RAW,"revenue.csv"), parse_dates=["date"])
    return camps, spend, traffic, conv, cust, rev

def clean(spend, conv):
    # 1. Deduplicacion
    spend = spend.drop_duplicates(subset=["date","campaign_id"])
    conv = conv.drop_duplicates(subset=["conversion_id"])
    # 2. Nulos en spend: imputacion por mediana del canal
    spend["spend"] = spend.groupby("channel")["spend"].transform(lambda s: s.fillna(s.median()))
    # 3. Tipado y rangos
    spend["impressions"] = spend["impressions"].astype(int)
    spend["clicks"] = spend["clicks"].astype(int)
    # 4. Outliers: capping por IQR por canal (spend)
    for ch, grp in spend.groupby("channel"):
        q1, q3 = grp["spend"].quantile(0.25), grp["spend"].quantile(0.75)
        iqr = q3-q1
        cap = q3 + 3*iqr
        spend.loc[spend.channel==ch, "spend"] = spend.loc[spend.channel==ch, "spend"].clip(upper=cap)
    # 5. Clicks no puede exceder impressions
    spend["clicks"] = np.minimum(spend["clicks"], spend["impressions"])
    return spend, conv

def build_master(spend, traffic, conv, rev, camps):
    # Agregaciones diarias por campana-canal-fecha
    # traffic -> por fecha-campana
    traf_daily = traffic.groupby(["date","campaign_id","channel"], as_index=False).agg(
        sessions=("sessions","sum"), users=("users","sum"),
        bounce_rate=("bounce_rate","mean"), avg_duration=("avg_session_duration_sec","mean")
    )
    # conv -> por fecha-campana
    conv_daily = conv.groupby(["date","campaign_id","channel"], as_index=False).agg(
        conversions=("conversion_id","count"),
        purchases=("conversion_type", lambda x: (x=="purchase").sum()),
        conv_revenue=("revenue","sum")
    )
    # revenue -> por fecha-campana
    rev_daily = rev.groupby(["date","campaign_id","channel"], as_index=False).agg(
        revenue=("revenue","sum"), cost=("cost","sum"), profit=("profit","sum"), orders=("order_id","count")
    )
    # merge escalonado
    master = spend.merge(traf_daily, on=["date","campaign_id","channel"], how="left")
    master = master.merge(conv_daily, on=["date","campaign_id","channel"], how="left")
    master = master.merge(rev_daily, on=["date","campaign_id","channel"], how="left")
    master = master.merge(camps[["campaign_id","campaign_name","objective","region"]], on="campaign_id", how="left")
    # fill faltantes
    for c in ["sessions","users","conversions","purchases","conv_revenue","revenue","cost","profit","orders"]:
        master[c] = master[c].fillna(0)
    # KPIs derivados (vectorizado con numpy)
    master["ctr"] = np.where(master["impressions"]>0, master["clicks"]/master["impressions"], 0)
    master["cpc"] = np.where(master["clicks"]>0, master["spend"]/master["clicks"], 0)
    master["cvr"] = np.where(master["clicks"]>0, master["conversions"]/master["clicks"], 0)
    master["purchase_cvr"] = np.where(master["clicks"]>0, master["purchases"]/master["clicks"], 0)
    master["cpa"] = np.where(master["conversions"]>0, master["spend"]/master["conversions"], np.nan)
    master["cac_proxy"] = np.where(master["purchases"]>0, master["spend"]/master["purchases"], np.nan)
    master["roas"] = np.where(master["spend"]>0, master["revenue"]/master["spend"], 0)
    master["profit_margin"] = np.where(master["revenue"]>0, master["profit"]/master["revenue"], 0)
    master["month"] = master["date"].dt.to_period("M").astype(str)
    master["quarter"] = master["date"].dt.quarter
    return master

def kpis(master, camps, customers):
    # canal
    ch = master.groupby("channel", as_index=False).agg(
        spend=("spend","sum"), impressions=("impressions","sum"), clicks=("clicks","sum"),
        conversions=("conversions","sum"), purchases=("purchases","sum"),
        revenue=("revenue","sum"), profit=("profit","sum"), orders=("orders","sum"),
        sessions=("sessions","sum")
    )
    ch["ctr"] = ch["clicks"]/ch["impressions"]
    ch["cpc"] = ch["spend"]/ch["clicks"]
    ch["cvr"] = ch["conversions"]/ch["clicks"]
    ch["cpa"] = ch["spend"]/ch["conversions"]
    ch["roas"] = ch["revenue"]/ch["spend"]
    ch["profit_margin"] = ch["profit"]/ch["revenue"]
    ch["share_spend"] = ch["spend"]/ch["spend"].sum()
    ch["share_revenue"] = ch["revenue"]/ch["revenue"].sum()
    # CAC real con customers
    cust_by_ch = customers.groupby("acquisition_channel").size().reset_index(name="new_customers")
    ch = ch.merge(cust_by_ch, left_on="channel", right_on="acquisition_channel", how="left")
    ch["cac"] = ch["spend"]/ch["new_customers"]
    ch.drop(columns=["acquisition_channel"], inplace=True)
    ch = ch.sort_values("roas", ascending=False)

    # campana
    camp = master.groupby(["campaign_id","channel","campaign_name","objective","region"], as_index=False).agg(
        spend=("spend","sum"), clicks=("clicks","sum"), impressions=("impressions","sum"),
        conversions=("conversions","sum"), revenue=("revenue","sum"), profit=("profit","sum"),
        days_active=("date","nunique")
    )
    camp["ctr"] = camp["clicks"]/camp["impressions"]
    camp["cvr"] = camp["conversions"]/camp["clicks"]
    camp["cpa"] = camp["spend"]/camp["conversions"]
    camp["roas"] = np.where(camp["spend"]>0, camp["revenue"]/camp["spend"], 0)
    camp["profit_margin"] = camp["profit"]/camp["revenue"]
    camp["avg_daily_spend"] = camp["spend"]/camp["days_active"]

    # mensual
    monthly = master.groupby("month", as_index=False).agg(
        spend=("spend","sum"), revenue=("revenue","sum"), profit=("profit","sum"),
        clicks=("clicks","sum"), conversions=("conversions","sum"), impressions=("impressions","sum")
    )
    monthly["roas"] = monthly["revenue"]/monthly["spend"]
    monthly["cpa"] = monthly["spend"]/monthly["conversions"]
    monthly["ctr"] = monthly["clicks"]/monthly["impressions"]
    monthly["cvr"] = monthly["conversions"]/monthly["clicks"]
    monthly = monthly.sort_values("month")

    # pivot_table ejemplo: ROAS por canal x trimestre
    pivot_roas = master.pivot_table(values="roas", index="channel", columns="quarter", aggfunc="mean").round(2)
    # pivot spend por region x canal
    pivot_region = master.pivot_table(values="spend", index="region", columns="channel", aggfunc="sum").round(0)

    # dispositivo y region agregados
    by_device = master.merge(pd.read_csv(os.path.join(RAW,"traffic.csv"), parse_dates=["date"]).groupby(["date","campaign_id"], as_index=False).agg(sessions=("sessions","sum")), on=["date","campaign_id"], how="left", suffixes=("","_t"))
    # para simplicidad, usamos conversions device
    conv = pd.read_csv(os.path.join(RAW,"conversions.csv"))
    dev_kpi = conv.groupby("device", as_index=False).agg(conversions=("conversion_id","count"), revenue=("revenue","sum"))
    reg_kpi = conv.groupby("region", as_index=False).agg(conversions=("conversion_id","count"), revenue=("revenue","sum"))

    return ch, camp, monthly, pivot_roas, pivot_region, dev_kpi, reg_kpi

def main():
    camps, spend, traffic, conv, cust, rev = load()
    print(f"Raw shapes: camps {camps.shape}, spend {spend.shape}, traffic {traffic.shape}, conv {conv.shape}, cust {cust.shape}, rev {rev.shape}")
    spend, conv = clean(spend, conv)
    print(f"After clean: spend {spend.shape}, conv {conv.shape} | nulos spend: {spend['spend'].isna().sum()}")
    master = build_master(spend, traffic, conv, rev, camps)
    print(f"Master: {master.shape} | {master['month'].nunique()} meses | {master['channel'].nunique()} canales")
    ch, camp, monthly, pivot_roas, pivot_region, dev_kpi, reg_kpi = kpis(master, camps, cust)

    # Guardar
    master.to_csv(os.path.join(PROC,"marketing_master.csv"), index=False)
    ch.to_csv(os.path.join(PROC,"kpi_channel.csv"), index=False)
    camp.to_csv(os.path.join(PROC,"kpi_campaign.csv"), index=False)
    monthly.to_csv(os.path.join(PROC,"kpi_monthly.csv"), index=False)
    pivot_roas.to_csv(os.path.join(PROC,"pivot_roas_quarter.csv"))
    pivot_region.to_csv(os.path.join(PROC,"pivot_spend_region.csv"))
    dev_kpi.to_csv(os.path.join(PROC,"kpi_device.csv"), index=False)
    reg_kpi.to_csv(os.path.join(PROC,"kpi_region.csv"), index=False)

    print("\nKPIs por canal:")
    print(ch.to_string(index=False, float_format=lambda x: f"{x:,.2f}"))
    print("\nTop 5 campanas por ROAS:")
    print(camp.sort_values("roas", ascending=False).head().to_string(index=False))
    print("\nTendencia mensual:")
    print(monthly.to_string(index=False))
    print(f"\nArchivos guardados en {PROC}")

if __name__ == "__main__":
    main()
