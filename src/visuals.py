"""
visuals.py — Genera figuras estaticas Matplotlib/Seaborn para reports/figures
"""
import os, pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

PROC = os.path.join(os.path.dirname(__file__), "..", "data", "processed")
FIG = os.path.join(os.path.dirname(__file__), "..", "reports", "figures")
os.makedirs(FIG, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.dpi"] = 150
plt.rcParams["font.family"] = "DejaVu Sans"

COLORS = {"Google Ads":"#4285F4","Meta Ads":"#1877F2","TikTok Ads":"#000000","Email Marketing":"#34A853"}

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, name), bbox_inches="tight")
    plt.close(fig)
    print(f"saved {name}")

def main():
    ch = pd.read_csv(os.path.join(PROC,"kpi_channel.csv"))
    camp = pd.read_csv(os.path.join(PROC,"kpi_campaign.csv"))
    monthly = pd.read_csv(os.path.join(PROC,"kpi_monthly.csv"))
    master = pd.read_csv(os.path.join(PROC,"marketing_master.csv"), parse_dates=["date"])

    # 1. Spend by Channel (donut style bar)
    fig, ax = plt.subplots(figsize=(7,5))
    ax.pie(ch["spend"], labels=ch["channel"], autopct="%1.1f%%", colors=[COLORS[c] for c in ch["channel"]], startangle=140, wedgeprops=dict(width=0.45))
    ax.set_title("Share of Spend by Channel (2024)", fontsize=13, weight="bold")
    save(fig, "01_spend_by_channel.png")

    # 2. Revenue by Channel
    fig, ax = plt.subplots(figsize=(8,4.5))
    sns.barplot(data=ch.sort_values("revenue"), x="revenue", y="channel", palette=[COLORS[c] for c in ch.sort_values("revenue")["channel"]], ax=ax)
    ax.set_title("Revenue by Channel", weight="bold")
    ax.set_xlabel("Revenue ($)")
    for i, v in enumerate(ch.sort_values("revenue")["revenue"]):
        ax.text(v+5000, i, f"${v:,.0f}", va="center", fontsize=9)
    save(fig, "02_revenue_by_channel.png")

    # 3. ROAS by Channel con benchmark
    fig, ax = plt.subplots(figsize=(7,4.5))
    order = ch.sort_values("roas", ascending=False)
    sns.barplot(data=order, x="roas", y="channel", palette=[COLORS[c] for c in order["channel"]], ax=ax)
    ax.axvline(3.0, color="red", ls="--", label="Benchmark ROAS 3.0")
    ax.axvline(1.0, color="gray", ls=":", label="Break-even")
    ax.set_title("ROAS by Channel (Benchmark = 3.0)", weight="bold")
    ax.legend()
    for i, v in enumerate(order["roas"]):
        ax.text(v+0.1, i, f"{v:.2f}x", va="center", fontsize=9, weight="bold")
    save(fig, "03_roas_by_channel.png")

    # 4. CPA vs CAC
    fig, ax = plt.subplots(figsize=(7,4.5))
    m = ch.melt(id_vars="channel", value_vars=["cpa","cac"], var_name="metric", value_name="value")
    sns.barplot(data=m, x="channel", y="value", hue="metric", ax=ax)
    ax.set_title("CPA vs CAC by Channel", weight="bold")
    ax.set_ylabel("Cost ($)")
    ax.tick_params(axis='x', rotation=15)
    save(fig, "04_cpa_cac_by_channel.png")

    # 5. Monthly Trends dual axis
    fig, ax1 = plt.subplots(figsize=(10,4.5))
    ax1.plot(monthly["month"], monthly["spend"], marker="o", color="#444", label="Spend")
    ax1.plot(monthly["month"], monthly["revenue"], marker="s", color="#34A853", label="Revenue")
    ax1.set_ylabel("Spend / Revenue ($)")
    ax1.tick_params(axis='x', rotation=30)
    ax1.legend(loc="upper left")
    ax2 = ax1.twinx()
    ax2.plot(monthly["month"], monthly["roas"], marker="^", color="#E53935", ls="--", label="ROAS")
    ax2.set_ylabel("ROAS")
    ax2.axhline(3, color="red", ls=":", alpha=0.5)
    plt.title("Monthly Spend, Revenue & ROAS (seasonality Q4 peak)", weight="bold", pad=15)
    fig.tight_layout()
    save(fig, "05_monthly_trends.png")

    # 6. Conversion Rate by Channel
    fig, ax = plt.subplots(figsize=(7,4.2))
    sns.barplot(data=ch.sort_values("cvr"), x="cvr", y="channel", ax=ax, palette=[COLORS[c] for c in ch.sort_values("cvr")["channel"]])
    ax.set_title("Conversion Rate (Conversions / Clicks) by Channel", weight="bold")
    ax.set_xlabel("CVR")
    ax.set_xlim(0, ch["cvr"].max()*1.3)
    for i, v in enumerate(ch.sort_values("cvr")["cvr"]):
        ax.text(v+0.0005, i, f"{v:.2%}", va="center", fontsize=9)
    save(fig, "06_cvr_by_channel.png")

    # 7. Campaign Performance scatter (ROAS vs Spend sized by Profit, colored by channel)
    fig, ax = plt.subplots(figsize=(9,5.5))
    for chn in camp["channel"].unique():
        sub = camp[camp.channel==chn]
        ax.scatter(sub["spend"], sub["roas"], s=sub["profit"].clip(lower=0)/800+20, alpha=0.7, label=chn, c=COLORS[chn], edgecolors="white", linewidth=0.7)
    ax.axhline(3, color="red", ls="--", lw=1, label="ROAS 3.0")
    ax.axhline(1, color="gray", ls=":", lw=1)
    ax.set_xlabel("Total Spend ($)")
    ax.set_ylabel("ROAS")
    ax.set_title("Campaign Performance: ROAS vs Spend (size = Profit)", weight="bold")
    ax.set_ylim(0, min(25, camp["roas"].max()*1.1))
    # annotate top 3 and bottom 3
    for _, r in camp.nlargest(3,"roas").iterrows():
        ax.annotate(r["campaign_id"], (r["spend"], r["roas"]), fontsize=7, xytext=(5,5), textcoords="offset points")
    for _, r in camp.nsmallest(3,"roas").iterrows():
        ax.annotate(r["campaign_id"], (r["spend"], r["roas"]), fontsize=7, xytext=(5,-8), textcoords="offset points")
    ax.legend()
    save(fig, "07_campaign_scatter.png")

    # 8. Regional Performance
    reg = pd.read_csv(os.path.join(PROC,"kpi_region.csv"))
    # need spend by region from master
    reg_spend = master.groupby("region", as_index=False)["spend"].sum()
    reg = reg.merge(reg_spend, on="region", how="left")
    reg["roas"] = reg["revenue"]/reg["spend"]
    fig, axes = plt.subplots(1,2, figsize=(11,4.5))
    sns.barplot(data=reg.sort_values("spend"), x="spend", y="region", ax=axes[0], color="#5B8DEF")
    axes[0].set_title("Spend by Region", weight="bold")
    sns.barplot(data=reg.sort_values("roas"), x="roas", y="region", ax=axes[1], color="#34A853")
    axes[1].set_title("Revenue/ROAS proxy by Region", weight="bold")
    axes[1].axvline(1, color="gray", ls=":")
    save(fig, "08_regional.png")

    # 9. Device + Funnel heatmap ROAS by channel x quarter
    pivot = pd.read_csv(os.path.join(PROC,"pivot_roas_quarter.csv"), index_col=0)
    fig, ax = plt.subplots(figsize=(7,4))
    sns.heatmap(pivot, annot=True, fmt=".2f", cmap="RdYlGn", center=2.0, ax=ax, cbar_kws=dict(label="ROAS"))
    ax.set_title("ROAS by Channel x Quarter", weight="bold")
    save(fig, "09_heatmap_roas_quarter.png")

    # 10. Pareto 80/20 campaigns by revenue
    camp_sorted = camp.sort_values("revenue", ascending=False).copy()
    camp_sorted["cum_revenue_pct"] = camp_sorted["revenue"].cumsum()/camp_sorted["revenue"].sum()*100
    fig, ax = plt.subplots(figsize=(10,4.5))
    ax.bar(range(len(camp_sorted)), camp_sorted["revenue"], color="#5B8DEF")
    ax2 = ax.twinx()
    ax2.plot(range(len(camp_sorted)), camp_sorted["cum_revenue_pct"], color="red", marker="o", ms=3)
    ax2.axhline(80, color="red", ls="--")
    ax.set_xlabel("Campaigns (ranked by Revenue)")
    ax.set_ylabel("Revenue ($)")
    ax2.set_ylabel("Cumulative %")
    plt.title("Pareto: Revenue Concentration by Campaign (80/20)", weight="bold")
    save(fig, "10_pareto_campaigns.png")

    print("All figures saved to", FIG)

if __name__ == "__main__":
    main()
