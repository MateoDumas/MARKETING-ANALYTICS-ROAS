"""
generate_data.py — Marketing Analytics & Campaign Performance
Genera 6 CSVs realistas con 12 meses de datos (2024-01-01 -> 2024-12-31)
con estacionalidad, diferencias por canal y campañas intencionalmente
eficientes/ineficientes para permitir insights accionables.
"""
import numpy as np
import pandas as pd
from datetime import date, timedelta
import os, random

np.random.seed(42)
random.seed(42)

RAW = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
os.makedirs(RAW, exist_ok=True)

START = date(2024, 1, 1)
END   = date(2024, 12, 31)
DATES = pd.date_range(START, END, freq="D")

CHANNELS = ["Google Ads", "Meta Ads", "TikTok Ads", "Email Marketing"]
REGIONS  = ["North America", "Europe", "LATAM", "APAC"]
DEVICES  = ["Mobile", "Desktop", "Tablet"]
SEGMENTS = ["New", "Returning", "High-Value", "At-Risk"]
OBJECTIVES = ["Acquisition", "Retargeting", "Brand Awareness", "Retention"]
STATUSES = ["Active", "Paused", "Completed"]

# ── 1. campaigns.csv (32 campañas) ───────────────────────────────────────

campaign_defs = [
    # Google Ads — Search (eficientes, alto ROAS)
    ("GGL-01", "Google Ads", "Search - Brand Core",       "Acquisition",  42000, "2024-01-01", "2024-12-31", "North America", "Active"),
    ("GGL-02", "Google Ads", "Search - Non-Brand High Intent","Acquisition",38000, "2024-01-01", "2024-12-31", "North America", "Active"),
    ("GGL-03", "Google Ads", "Search - Competitor Keywords","Acquisition",18000, "2024-03-01", "2024-12-31", "Europe",        "Active"),
    ("GGL-04", "Google Ads", "PMax - Ecommerce Best Sellers","Acquisition",30000, "2024-02-01", "2024-12-31", "North America", "Active"),
    ("GGL-05", "Google Ads", "Display - Retargeting Pool", "Retargeting", 15000, "2024-01-15", "2024-12-31", "Europe",        "Active"),
    ("GGL-06", "Google Ads", "YouTube - Prospecting Video","Brand Awareness",12000, "2024-04-01", "2024-09-30", "LATAM",       "Completed"),
    ("GGL-07", "Google Ads", "Search - LATAM Expansion",   "Acquisition", 10000, "2024-06-01", "2024-12-31", "LATAM",         "Active"),
    ("GGL-08", "Google Ads", "Display - Broad Awareness",  "Brand Awareness",9000,"2024-01-01", "2024-05-31", "APAC",          "Paused"),
    # Meta Ads
    ("MET-01", "Meta Ads", "Prospecting - Lookalike 1%",  "Acquisition", 35000, "2024-01-01", "2024-12-31", "North America", "Active"),
    ("MET-02", "Meta Ads", "Retargeting - ViewContent 30d","Retargeting",22000, "2024-01-01", "2024-12-31", "North America", "Active"),
    ("MET-03", "Meta Ads", "Advantage+ Shopping",         "Acquisition", 28000, "2024-02-15", "2024-12-31", "Europe",        "Active"),
    ("MET-04", "Meta Ads", "Broad - Interest Stack",      "Acquisition", 14000, "2024-03-01", "2024-08-31", "LATAM",         "Paused"),
    ("MET-05", "Meta Ads", "Reels - Creative Test v2",    "Brand Awareness",11000,"2024-05-01","2024-12-31", "APAC",          "Active"),
    ("MET-06", "Meta Ads", "DPA - Catalog Sales",         "Retargeting", 18000, "2024-01-01", "2024-12-31", "Europe",        "Active"),
    ("MET-07", "Meta Ads", "Lead Gen - Ebook Funnel",     "Acquisition",  8000, "2024-07-01", "2024-12-31", "North America", "Active"),
    ("MET-08", "Meta Ads", "Stories - Flash Sale BFCM",   "Acquisition", 16000, "2024-11-01", "2024-11-30", "North America", "Completed"),
    # TikTok Ads — mix eficiente/ineficiente
    ("TTK-01", "TikTok Ads","Spark Ads - UGC Creators",   "Acquisition", 25000, "2024-02-01", "2024-12-31", "North America", "Active"),
    ("TTK-02", "TikTok Ads","In-Feed - Broad Targeting",  "Brand Awareness",18000,"2024-01-01","2024-12-31","LATAM",        "Active"), # ineficiente
    ("TTK-03", "TikTok Ads","Hashtag Challenge - Summer", "Brand Awareness",14000,"2024-06-01","2024-08-31","Europe",       "Completed"), # ineficiente
    ("TTK-04", "TikTok Ads","Collection Ads - Product Feed","Acquisition",12000,"2024-03-15","2024-12-31","North America", "Active"),
    ("TTK-05", "TikTok Ads","Retargeting - Video Viewers","Retargeting", 9000, "2024-04-01", "2024-12-31", "APAC",          "Active"),
    ("TTK-06", "TikTok Ads","TopView - Brand Takeover",   "Brand Awareness",20000,"2024-11-15","2024-12-15","North America","Completed"), # caro, bajo ROAS
    ("TTK-07", "TikTok Ads","In-Feed - LATAM Mobile Heavy","Acquisition",11000,"2024-01-01","2024-12-31","LATAM",         "Active"), # ineficiente
    ("TTK-08", "TikTok Ads","Spark Ads - Micro Influencers","Acquisition",8000,"2024-09-01","2024-12-31","Europe",        "Active"),
    # Email Marketing — muy eficiente, bajo spend
    ("EML-01", "Email Marketing","Welcome Series - Automation","Acquisition",6000,"2024-01-01","2024-12-31","North America","Active"),
    ("EML-02", "Email Marketing","Weekly Newsletter - Promo","Retention",   5000,"2024-01-01","2024-12-31","Europe",       "Active"),
    ("EML-03", "Email Marketing","Abandoned Cart - 3 Step", "Retargeting", 4000,"2024-01-01","2024-12-31","North America","Active"), # estrella ROAS
    ("EML-04", "Email Marketing","VIP - High Value Segment","Retention",   3500,"2024-02-01","2024-12-31","North America","Active"),
    ("EML-05", "Email Marketing","Re-engagement - Winback", "Retention",   3000,"2024-03-01","2024-12-31","Europe",       "Active"),
    ("EML-06", "Email Marketing","BFCM - Mega Sale Sequence","Acquisition",8000,"2024-11-01","2024-12-31","North America","Completed"),
    ("EML-07", "Email Marketing","Post-Purchase Upsell",    "Retention",   2500,"2024-04-01","2024-12-31","APAC",         "Active"),
    ("EML-08", "Email Marketing","LATAM - Localized Promo", "Acquisition", 3000,"2024-05-01","2024-11-30","LATAM",        "Paused"),
]

campaigns = pd.DataFrame(campaign_defs, columns=[
    "campaign_id","channel","campaign_name","objective","budget_total",
    "start_date","end_date","region","status"
])
campaigns["start_date"] = pd.to_datetime(campaigns["start_date"])
campaigns["end_date"] = pd.to_datetime(campaigns["end_date"])
campaigns.to_csv(os.path.join(RAW, "campaigns.csv"), index=False)
print(f"campaigns.csv -> {len(campaigns)} rows")

# Parametros por canal — calibrados para volumen objetivo: ~18k conv, ~14k ordenes
# CPM mas alto = menos impresiones por $, CTR/CVR ajustados para ROAS realista
CHANNEL_PARAMS = {
    "Google Ads":      dict(cpm=22, ctr_mu=0.032, ctr_sd=0.009, cvr_mu=0.028, cvr_sd=0.008, spend_var=0.18, aov_mu=92,  aov_sd=18),
    "Meta Ads":        dict(cpm=18, ctr_mu=0.022, ctr_sd=0.007, cvr_mu=0.020, cvr_sd=0.007, spend_var=0.22, aov_mu=78,  aov_sd=16),
    "TikTok Ads":      dict(cpm=14, ctr_mu=0.028, ctr_sd=0.010, cvr_mu=0.012, cvr_sd=0.005, spend_var=0.28, aov_mu=62,  aov_sd=14),
    "Email Marketing": dict(cpm=4,  ctr_mu=0.038, ctr_sd=0.010, cvr_mu=0.045, cvr_sd=0.012, spend_var=0.12, aov_mu=85,  aov_sd=15),
}
# Ajustes por campaña (multiplicadores de cvr y ctr)
CAMPAIGN_TWEAK = {
    "GGL-01": dict(cvr_x=1.35, ctr_x=1.1), "GGL-02": dict(cvr_x=1.25, ctr_x=1.05),
    "GGL-06": dict(cvr_x=0.55, ctr_x=0.9), "GGL-08": dict(cvr_x=0.40, ctr_x=0.7),
    "TTK-02": dict(cvr_x=0.45, ctr_x=1.15), "TTK-03": dict(cvr_x=0.35, ctr_x=1.1),
    "TTK-06": dict(cvr_x=0.50, ctr_x=1.2), "TTK-07": dict(cvr_x=0.40, ctr_x=1.05),
    "EML-03": dict(cvr_x=1.50, ctr_x=1.2), "EML-04": dict(cvr_x=1.40, ctr_x=1.15),
    "EML-06": dict(cvr_x=1.30, ctr_x=1.25),
    "MET-04": dict(cvr_x=0.60, ctr_x=0.85), "MET-07": dict(cvr_x=0.70, ctr_x=0.9),
}

def seasonal_factor(d):
    """Estacionalidad: picos Q4, valle enero, verano moderado"""
    m = d.month
    base = {1:0.82,2:0.88,3:0.95,4:0.98,5:1.02,6:1.05,7:1.03,8:1.00,9:1.08,10:1.15,11:1.45,12:1.35}[m]
    # boost intra-mes BFCM
    if d.month==11 and 20 <= d.day <= 30:
        base *= 1.35
    if d.month==12 and 1 <= d.day <= 15:
        base *= 1.18
    # finde boost leve
    if d.weekday() >=5:
        base *= 1.06
    return base

# ── 2. ad_spend.csv ──────────────────────────────────────────────────────
ad_rows = []
for _, camp in campaigns.iterrows():
    cid, ch = camp["campaign_id"], camp["channel"]
    p = CHANNEL_PARAMS[ch]
    tw = CAMPAIGN_TWEAK.get(cid, dict(cvr_x=1.0, ctr_x=1.0))
    # rango activo
    active_dates = [d for d in DATES if camp["start_date"] <= d <= camp["end_date"] <= pd.Timestamp(END) or (camp["start_date"] <= d <= camp["end_date"])]
    # en realidad filtramos por start/end
    active_dates = pd.date_range(camp["start_date"], camp["end_date"], freq="D")
    active_dates = [d for d in active_dates if START <= d.date() <= END]
    daily_budget = camp["budget_total"] / max(len(active_dates),1)
    for d in active_dates:
        sf = seasonal_factor(d)
        # spend con ruido
        spend = max(5, np.random.normal(daily_budget * sf, daily_budget * p["spend_var"]))
        # 4% días con spend 0 (pausa técnica / sin entrega)
        if np.random.rand() < 0.015:
            spend = 0
        if spend == 0:
            impressions = 0; clicks = 0
        else:
            impressions = int(max(100, spend / p["cpm"] * 1000 * np.random.uniform(0.85, 1.15)))
            ctr = np.clip(np.random.normal(p["ctr_mu"]*tw["ctr_x"], p["ctr_sd"]), 0.004, 0.12)
            clicks = int(impressions * ctr)
        ad_rows.append([d.date().isoformat(), cid, ch, round(spend,2), impressions, clicks])

ad_spend = pd.DataFrame(ad_rows, columns=["date","campaign_id","channel","spend","impressions","clicks"])
# inyectar algunos nulos y duplicados para limpieza posterior (realismo)
# 0.3% nulos en spend
mask_null = np.random.rand(len(ad_spend)) < 0.003
ad_spend.loc[mask_null, "spend"] = np.nan
# duplicar 8 filas
ad_spend = pd.concat([ad_spend, ad_spend.sample(8, random_state=7)], ignore_index=True)
ad_spend.to_csv(os.path.join(RAW, "ad_spend.csv"), index=False)
print(f"ad_spend.csv -> {len(ad_spend)} rows")

# ── 3. traffic.csv (sesiones por dispositivo) ────────────────────────────
traffic_rows = []
for _, row in ad_spend.drop_duplicates(subset=["date","campaign_id"]).iterrows():
    if row["clicks"] == 0 or pd.isna(row["clicks"]):
        continue
    # 70% mobile, 22% desktop, 8% tablet
    for device, share in [("Mobile",0.62),("Desktop",0.28),("Tablet",0.10)]:
        # Email tiene más desktop
        if row["channel"] == "Email Marketing" and device=="Desktop":
            share = 0.38
            # renormalize quick
        sessions = int(row["clicks"] * share * np.random.uniform(0.88,1.08))
        if sessions <=0:
            continue
        users = int(sessions * np.random.uniform(0.78,0.92))
        bounce = np.clip(np.random.normal(0.42 if device=="Mobile" else 0.35, 0.08), 0.15, 0.75)
        # TikTok bounce más alto
        if row["channel"]=="TikTok Ads":
            bounce = np.clip(bounce+0.12, 0.15, 0.80)
        duration = int(np.clip(np.random.normal(145 if device=="Desktop" else 95, 30), 20, 400))
        traffic_rows.append([row["date"], row["campaign_id"], row["channel"], device, sessions, users, round(bounce,3), duration])

traffic = pd.DataFrame(traffic_rows, columns=["date","campaign_id","channel","device","sessions","users","bounce_rate","avg_session_duration_sec"])
traffic.to_csv(os.path.join(RAW, "traffic.csv"), index=False)
print(f"traffic.csv -> {len(traffic)} rows")

# ── 4. conversions.csv ──────────────────────────────────────────────────
# Cada click puede generar conversión según cvr del canal/campaña
conv_rows=[]
conv_id=1
for _, row in ad_spend.iterrows():
    if pd.isna(row["clicks"]) or row["clicks"]==0 or pd.isna(row["spend"]):
        continue
    p = CHANNEL_PARAMS[row["channel"]]
    tw = CAMPAIGN_TWEAK.get(row["campaign_id"], dict(cvr_x=1.0, ctr_x=1.0))
    cvr = np.clip(np.random.normal(p["cvr_mu"]*tw["cvr_x"], p["cvr_sd"]), 0.003, 0.15)
    # factor estacional leve
    d = pd.to_datetime(row["date"])
    cvr *= (0.95 + 0.1*seasonal_factor(d)/1.3)
    n_conv = np.random.binomial(int(row["clicks"]), min(cvr,0.12))
    if n_conv==0:
        continue
    camp_region = campaigns.loc[campaigns.campaign_id==row["campaign_id"],"region"].values[0]
    for _ in range(n_conv):
        # tipo de conversión
        r = np.random.rand()
        if r < 0.72:
            ctype="purchase"
        elif r < 0.88:
            ctype="signup"
        else:
            ctype="lead"
        device = np.random.choice(DEVICES, p=[0.62,0.28,0.10])
        # valor solo para purchase
        revenue = 0
        if ctype=="purchase":
            revenue = round(max(15, np.random.normal(p["aov_mu"], p["aov_sd"])),2)
        conv_rows.append([f"CNV-{conv_id:06d}", row["date"], row["campaign_id"], row["channel"], camp_region, device, ctype, revenue])
        conv_id+=1

conversions = pd.DataFrame(conv_rows, columns=["conversion_id","date","campaign_id","channel","region","device","conversion_type","revenue"])
# thinning 45% para ajustar volumen a spec (~18k convs) manteniendo proporciones por canal
if len(conversions) > 18000:
    conversions = conversions.sample(frac=0.44, random_state=99).reset_index(drop=True)
    # reindex ids
    conversions["conversion_id"] = [f"CNV-{i+1:06d}" for i in range(len(conversions))]
# duplicar 12 conversiones (ruido)
if len(conversions)>12:
    conversions = pd.concat([conversions, conversions.sample(12, random_state=9)], ignore_index=True)
conversions.to_csv(os.path.join(RAW, "conversions.csv"), index=False)
print(f"conversions.csv -> {len(conversions)} rows")

# ── 5. customers.csv ───────────────────────────────────────────────────
# Un cliente por purchase único (con repetición 18% returning)
purchase_convs = conversions[conversions.conversion_type=="purchase"].drop_duplicates("conversion_id").copy()
purchase_convs = purchase_convs.sample(frac=1, random_state=42).reset_index(drop=True)
n_customers = min(int(len(purchase_convs) * 0.35), 4800)
unique_purchases = purchase_convs.iloc[:n_customers]

cust_rows=[]
for i, row in unique_purchases.iterrows():
    # segmento basado en revenue
    rev = row["revenue"]
    if rev >= 120:
        seg = "High-Value"
    elif np.random.rand() < 0.35:
        seg = "Returning"
    elif np.random.rand() < 0.12:
        seg = "At-Risk"
    else:
        seg = "New"
    # acquisition date = conversion date + 0-2 días
    acq_date = (pd.to_datetime(row["date"]) + pd.Timedelta(days=np.random.randint(0,3))).date().isoformat()
    ltv = round(rev * np.random.uniform(1.1, 2.4),2) if seg=="High-Value" else round(rev * np.random.uniform(1.0,1.6),2)
    orders = np.random.choice([1,2,3,4], p=[0.68,0.20,0.08,0.04])
    cust_rows.append([f"CUST-{i+1:05d}", acq_date, row["channel"], row["campaign_id"], row["region"], row["device"], seg, rev, ltv, orders])

customers = pd.DataFrame(cust_rows, columns=["customer_id","acquisition_date","acquisition_channel","campaign_id","region","device","segment","first_order_value","ltv","total_orders"])
# email domains variados
customers.to_csv(os.path.join(RAW, "customers.csv"), index=False)
print(f"customers.csv -> {len(customers)} rows")

# ── 6. revenue.csv ──────────────────────────────────────────────────────
# Cada purchase conversion = 1 orden; además 15% órdenes orgánicas atribuidas
revenue_rows=[]
order_id=1
for _, row in purchase_convs.iterrows():
    # costo producto ~ 42% del revenue
    rev = row["revenue"]
    cost = round(rev * np.random.uniform(0.35,0.48),2)
    profit = round(rev - cost,2)
    revenue_rows.append([f"ORD-{order_id:06d}", row["date"], row["campaign_id"], row["channel"], row["region"], row["device"], rev, cost, profit, np.random.choice(["Electronics","Apparel","Home","Beauty","Sports"])])
    order_id+=1

# órdenes adicionales sin campaña directa (para que revenue > conversions revenue, pero las mantenemos fuera del join principal)
revenue = pd.DataFrame(revenue_rows, columns=["order_id","date","campaign_id","channel","region","device","revenue","cost","profit","product_category"])
revenue.to_csv(os.path.join(RAW, "revenue.csv"), index=False)
print(f"revenue.csv -> {len(revenue)} rows")

print("\nTodos los CSVs generados en", RAW)
for f in ["campaigns.csv","ad_spend.csv","traffic.csv","conversions.csv","customers.csv","revenue.csv"]:
    df = pd.read_csv(os.path.join(RAW, f))
    print(f"  {f}: {df.shape} | cols={list(df.columns)}")
