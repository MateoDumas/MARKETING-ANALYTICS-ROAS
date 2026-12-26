# Marketing Analytics & Campaign Performance

> End-to-end **Marketing Analytics** project simulating a Data Analyst evaluating 4 acquisition channels over 12 months to drive budget decisions.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.2-150458?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Dash-3F4F75?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green)

![Marketing dashboard with spend, revenue, conversions and ROAS by channel](docs/dashboard.png)

---

## 1. Business Problem

An e-commerce company invests in **Google Ads, Meta Ads, TikTok Ads, and Email Marketing** and needs to answer:

| Business Question |
|---|
| Which channel drives the highest **revenue**? |
| Which channel has the best **ROAS**? |
| Where is **budget being wasted**? |
| Which campaigns **convert** best? |
| What does it cost to acquire a **customer (CAC)**? |
| Which campaigns should be **scaled, optimized, or stopped**? |

---

## 2. Project Structure

```
MARKETING ANALYTICS & ROAS/
├── data/
│   ├── raw/               # 6 generated CSVs (12 months)
│   │   ├── campaigns.csv
│   │   ├── ad_spend.csv
│   │   ├── traffic.csv
│   │   ├── conversions.csv
│   │   ├── customers.csv
│   │   └── revenue.csv
│   └── processed/
│       ├── marketing_master.csv
│       ├── kpi_channel.csv
│       ├── kpi_campaign.csv
│       └── kpi_monthly.csv
├── notebooks/
│   ├── 01_data_generation.ipynb
│   ├── 02_data_processing.ipynb
│   └── 03_eda_analysis.ipynb
├── reports/
│   ├── figures/           # Matplotlib/Seaborn exports
│   └── insights_report.md
├── dashboard/
│   ├── app.py             # Interactive Plotly Dash
│   └── assets/style.css
├── src/
│   ├── generate_data.py
│   ├── processing.py
│   └── visuals.py
└── requirements.txt
```

---

## 3. Datasets

| File | Grain | Rows ~ | Description |
|---|---|---|---|
| `campaigns.csv` | campaign | 32 | Campaign catalog: channel, objective, budget, region, dates |
| `ad_spend.csv` | campaign x day | ~8,500 | Daily spend, impressions, clicks |
| `traffic.csv` | campaign x day x device | ~25,000 | Sessions, users, bounce rate, duration |
| `conversions.csv` | conversion | ~18,000 | Conversion events (purchase / signup / lead) |
| `customers.csv` | customer | ~4,600 | Unique customers: acquisition channel, segment, region, LTV |
| `revenue.csv` | order | ~13,000 | Orders with revenue, cost, profit, product category |

Period: **2024-01-01 → 2024-12-31** (full 12 months) with realistic seasonality (Black Friday / Cyber Monday / Christmas peaks).

---

## 4. KPI Definitions

| KPI | Formula | Interpretation | Internal Benchmark |
|---|---|---|---|
| **Impressions** | `SUM(impressions)` | Times the ad was shown | — |
| **Clicks** | `SUM(clicks)` | Total clicks on ads | — |
| **CTR** | `Clicks / Impressions` | Creative ability to attract attention | >1.5% good |
| **CPC** | `Spend / Clicks` | Cost per click | < $0.80 good |
| **Conversions** | `COUNT(conversions)` | Valuable actions completed | — |
| **Conversion Rate (CVR)** | `Conversions / Clicks` | % of clicks that convert | >3% good |
| **CPA** | `Spend / Conversions` | Cost per acquisition (conversion) | < $18 good |
| **CAC** | `Spend / New Customers` | Cost per newly acquired customer | < $35 good |
| **Revenue** | `SUM(revenue)` | Marketing-attributed revenue | — |
| **ROAS** | `Revenue / Spend` | Return per $1 invested | >3.0 profitable |
| **Profit** | `Revenue - Spend` | Net marketing profit | >0 positive |
| **Profit Margin** | `Profit / Revenue` | Margin on revenue | >40% healthy |

> **Note:** `CPA` uses *conversions* (incl. leads/signups), `CAC` uses *unique new customers*. ROAS >3 means $3 returned per $1 spent.

---

## 5. Data Processing

Stack: `pandas`, `numpy`, `merge`, `groupby`, `pivot_table`, `melt`, `cut/qcut`.

### Pipeline
1. **Cleaning:** date typing, deduplication, null handling (median imputation per channel), outlier capping (IQR per channel).
2. **Transformation:** derived KPIs (CTR, CPC, CPA, ROAS), channel name normalization, funnel stage creation.
3. **Integration:** `merge` of 6 CSVs into `marketing_master` at campaign-day-channel grain.
4. **Aggregation:** `groupby` + `pivot_table` for views by channel, campaign, month, region, segment, device.
5. **Documentation:** every decision is commented in `notebooks/02_data_processing.ipynb` and `src/processing.py`.

---

## 6. Analysis

Dimensions compared:
- **Channel** (Google / Meta / TikTok / Email)
- **Campaign** (32 campaigns by funnel stage)
- **Time** (monthly, quarterly, WoW)
- **Region** (North America, Europe, LATAM, APAC)
- **Segment** (New, Returning, High-Value, At-Risk)
- **Device** (Mobile, Desktop, Tablet)

Trends found: Q4 seasonality, creative fatigue, Mobile vs Desktop divergence.

---

## 7. Visualization

| Library | Usage |
|---|---|
| **Matplotlib + Seaborn** | Static exploratory analysis (`reports/figures`) |
| **Plotly** | Interactive dashboard with filters |

Charts: stacked bars, time series, heatmaps, treemaps, ROAS vs Spend scatter, funnel, campaign Pareto.

---

## 8. Dashboard — Marketing Overview

Run:

```bash
py dashboard/app.py
# open http://127.0.0.1:8050
```

**Header KPIs:** Total Spend · Revenue · Conversions · CPA · ROAS · Profit

**Charts:**
- Spend by Channel (donut)
- Revenue by Channel (bar)
- ROAS by Channel (bar with 3.0 benchmark)
- Conversion Rate by Channel
- Campaign Performance (bubble scatter)
- Monthly Trends (dual Spend/Revenue + ROAS line)
- Regional Performance (bar)
- Filters: Date range · Channel · Region · Device

---

## 9. Business Analysis — 8 Insights

See `reports/insights_report.md` for full detail in *What / Why / Action* format.

TL;DR: Email dominates efficiency (ROAS 21.2), TikTok wastes 23% of budget with high CTR but collapsed CVR, Google Search is the paid revenue engine, LATAM-Mobile-TikTok is structurally unprofitable, etc.

---

## 10. Final Campaign Ranking

| Decision | Criterion |
|---|---|
| **Scale** | ROAS ≥4.0 (Email) / ≥1.6 (paid), CVR ≥1.2%, high profit, stable trend |
| **Optimize** | ROAS 0.9–1.6 with fixable CTR/CVR, CPA near threshold |
| **Monitor** | New (<90 days) or seasonal campaigns, insufficient data |
| **Stop** | ROAS <0.7, CPA >$90, CVR <0.6%, declining 2+ months |

Full table in `reports/insights_report.md`.

---

## 11. How to Reproduce

```bash
# 1. Install dependencies
py -m pip install -r requirements.txt

# 2. Generate data (optional, already in data/raw)
py src/generate_data.py

# 3. Process and build KPIs
py src/processing.py

# 4. Generate static figures
py src/visuals.py

# 5. Launch dashboard
py dashboard/app.py
```

---

## 12. Key Design Decisions

| Decision | Rationale |
|---|---|
| No ML | Focus on descriptive/diagnostic analytics for direct decisions |
| Last-click attribution | Simplicity and e-commerce standard without multi-touch data |
| 12-month window | Captures full seasonality and enables YoY comparison |
| IQR outlier capping per channel | Each channel has different scale; global capping would distort Email |
| CAC separate from CPA | Leads ≠ customers; blending inflates apparent efficiency |

---

*Author: Data Analytics Portfolio — 2024 · Stack: Python, Pandas, Plotly Dash*
