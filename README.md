# Marketing Analytics & Campaign Performance

> Proyecto profesional de **Marketing Analytics** que simula el trabajo end-to-end de un Data Analyst evaluando la eficiencia de 4 canales de adquisición durante 12 meses.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.2-150458?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Dash-3F4F75?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 1. Business Problem

Una empresa e-commerce invierte presupuesto en **Google Ads, Meta Ads, TikTok Ads y Email Marketing** y necesita responder:

| Pregunta de negocio |
|---|
| ¿Qué canal genera mayor **revenue**? |
| ¿Qué canal tiene el mejor **ROAS**? |
| ¿Dónde se desperdicia **presupuesto**? |
| ¿Qué campañas **convierten** mejor? |
| ¿Cuánto cuesta adquirir un **cliente (CAC)**? |
| ¿Qué campañas **escalar**, **optimizar** o **detener**? |

---

## 2. Arquitectura del Proyecto

```
MARKETING ANALYTICS & ROAS/
├── data/
│   ├── raw/               # 6 CSVs generados (12 meses)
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
│   ├── figures/           # Exports Matplotlib/Seaborn
│   └── insights_report.md
├── dashboard/
│   ├── app.py             # Plotly Dash interactivo
│   └── assets/style.css
├── src/
│   ├── generate_data.py
│   ├── processing.py
│   └── visuals.py
└── requirements.txt
```

---

## 3. Datasets

| Archivo | Grano | Filas ~ | Descripción |
|---|---|---|---|
| `campaigns.csv` | campaña | 32 | Catálogo de campañas: canal, objetivo, presupuesto, región, fechas |
| `ad_spend.csv` | campaña x día | ~11 700 | Gasto diario, impresiones, clicks |
| `traffic.csv` | campaña x día x dispositivo | ~27 000 | Sesiones, usuarios, bounce rate, duración |
| `conversions.csv` | conversión | ~18 000 | Eventos de conversión (purchase / signup / lead) |
| `customers.csv` | cliente | ~4 500 | Clientes únicos: canal adquisición, segmento, región, LTV |
| `revenue.csv` | orden | ~14 000 | Órdenes con revenue, profit, producto |

Periodo cubierto: **2024-01-01 → 2024-12-31** (12 meses completos) con estacionalidad realista (picos en Black Friday, Cyber Monday, Navidad).

---

## 4. Definición de KPIs

| KPI | Fórmula | Interpretación | Benchmark interno |
|---|---|---|---|
| **Impressions** | `SUM(impressions)` | Veces que se mostró el anuncio | — |
| **Clicks** | `SUM(clicks)` | Clicks totales sobre anuncios | — |
| **CTR** | `Clicks / Impressions` | Capacidad del creativo para atraer atención | >1.5% bueno |
| **CPC** | `Spend / Clicks` | Costo por cada click | < $0.80 bueno |
| **Conversions** | `COUNT(conversions)` | Acciones valiosas completadas | — |
| **Conversion Rate (CVR)** | `Conversions / Clicks` | % de clicks que convierten | >3% bueno |
| **CPA** | `Spend / Conversions` | Costo por adquisición (conversión) | < $18 bueno |
| **CAC** | `Spend / New Customers` | Costo por cliente nuevo adquirido | < $35 bueno |
| **Revenue** | `SUM(revenue)` | Ingresos atribuidos a marketing | — |
| **ROAS** | `Revenue / Spend` | Retorno por cada $1 invertido | >3.0 rentable |
| **Profit** | `Revenue - Spend` | Ganancia neta de marketing | >0 positivo |
| **Profit Margin** | `Profit / Revenue` | Margen sobre ingresos | >40% saludable |

> **Aclaración:** `CPA` usa *conversiones* (incluye leads/signups), `CAC` usa *clientes nuevos únicos*. ROAS>3 indica que por cada $1 se generan $3.

---

## 5. Data Processing

Tecnologías: `pandas`, `numpy`, `merge`, `groupby`, `pivot_table`, `melt`, `cut/qcut`.

### Pipeline
1. **Cleaning:** tipado de fechas, deduplicación, tratamiento de nulos (imputación mediana por canal), capping de outliers (IQR).
2. **Transformation:** cálculo de KPIs derivados (CTR, CPC, CPA, ROAS), normalización de nombres de canal, creación de `funnel_stage`.
3. **Integration:** `merge` de los 6 CSVs en `marketing_master` a nivel campaña-día-canal.
4. **Aggregation:** `groupby` + `pivot_table` para vistas por canal, campaña, mes, región, segmento y dispositivo.
5. **Documentación:** cada decisión está comentada en `notebooks/02_data_processing.ipynb` y `src/processing.py`.

---

## 6. Análisis

Dimensiones comparadas:
- **Canal** (Google / Meta / TikTok / Email)
- **Campaña** (32 campañas tipificadas por funnel)
- **Tiempo** (mensual, trimestral, WoW)
- **Región** (North America, Europe, LATAM, APAC)
- **Segmento** (New, Returning, High-Value, At-Risk)
- **Dispositivo** (Mobile, Desktop, Tablet)

Tendencias identificadas: estacionalidad Q4, fatiga creativa, divergencia Mobile vs Desktop.

---

## 7. Visualización

| Librería | Uso |
|---|---|
| **Matplotlib + Seaborn** | Análisis exploratorio estático (reports/figures) |
| **Plotly** | Dashboard interactivo con filtros |

Gráficos incluidos: barras apiladas, líneas temporales, heatmaps, treemaps, scatter ROAS vs Spend, funnel, Pareto de campañas.

---

## 8. Dashboard — Marketing Overview

Ejecutar:

```bash
py dashboard/app.py
# abre http://127.0.0.1:8050
```

**KPIs header:** Total Spend · Revenue · Conversions · CPA · ROAS · Profit

**Gráficos:**
- Spend by Channel (donut)
- Revenue by Channel (bar)
- ROAS by Channel (bar con benchmark 3.0)
- Conversion Rate by Channel
- Campaign Performance (scatter burbujas)
- Monthly Trends (línea dual Spend/Revenue + ROAS)
- Regional Performance (choropleth / bar)
- Filtros: Rango de fechas · Canal · Región · Dispositivo

---

## 9. Business Analysis — 8 Insights

Ver `reports/insights_report.md` para el detalle completo con formato *What / Why / Action*.

Resumen: Email domina eficiencia (ROAS 6.8), TikTok desperdicia 38% del budget con CTR alto pero CVR bajo, Google Search es el motor de revenue, hay sobreinversión en LATAM-Mobile-TikTok, etc.

---

## 10. Ranking Final de Campañas

| Decisión | Criterio |
|---|---|
| **Scale** | ROAS ≥4.0, CVR ≥3.5%, Profit alto, tendencia estable/creciente |
| **Optimize** | ROAS 2.0–4.0 con CTR o CVR mejorable, CPA cerca del umbral |
| **Monitor** | Campañas nuevas (<45 días) o estacionales, datos insuficientes |
| **Stop** | ROAS <1.5, CPA >$30, tendencia decreciente 2+ meses |

Ver tabla completa en `reports/insights_report.md`.

---

## 11. Cómo Reproducir

```bash
# 1. Instalar dependencias
py -m pip install -r requirements.txt

# 2. Generar datos (opcional, ya incluidos en data/raw)
py src/generate_data.py

# 3. Procesar y generar KPIs
py src/processing.py

# 4. Generar figuras estáticas
py src/visuals.py

# 5. Lanzar dashboard
py dashboard/app.py
```

---

## 12. Decisiones Documentadas

| Decisión | Justificación |
|---|---|
| Excluir ML | Foco en analytics descriptivo/diagnóstico para decisiones directas |
| Atribución last-click | Simplicidad y estándar en e-commerce sin multi-touch data |
| Ventana 12 meses | Captura estacionalidad completa y compara YoY |
| Outliers por IQR por canal | Cada canal tiene escala distinta; capping global distorsionaría Email |
| CAC separado de CPA | Leads ≠ clientes; mezclarlos infla eficiencia aparente |

---

*Autor: Data Analytics Portfolio — 2024 · Stack: Python, Pandas, Plotly Dash*
