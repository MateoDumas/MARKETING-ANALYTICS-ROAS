# Marketing Analytics — Insights Report

**Periodo:** 2024-01-01 → 2024-12-31 (12 meses)  
**Canales:** Google Ads · Meta Ads · TikTok Ads · Email Marketing  
**Campañas:** 32 · **Spend total:** $492,551 · **Revenue:** $1,103,853 · **ROAS global:** 2.24x · **Profit:** $645,593

---

## Resumen Ejecutivo

El negocio es **rentable a nivel agregado (ROAS 2.24)** pero con una **polarización extrema por canal**: Email genera el 61% del revenue con solo 6.4% del spend (ROAS 21.2), mientras TikTok y Meta destruyen valor (ROAS 0.50 y 0.67). El Q4 explica el 44% del revenue anual. Sin Email, el ROAS del mix pago cae a **0.95** (pérdida). La prioridad es **reallocar 30-35% del presupuesto** de TikTok/Meta hacia Google Search y Email automation.

![ROAS by Channel](../reports/figures/03_roas_by_channel.png)
![Monthly Trends](../reports/figures/05_monthly_trends.png)

---

## 8 Insights Accionables

### Insight 1 — Email domina la eficiencia pero su ROAS no es comparable 1:1

- **What happened?** Email Marketing invirtió $31,716 (6.4% del spend) y generó $673,666 (61% del revenue) con ROAS 21.2, CPA $2.86 y CVR 2.51%. La campaña **EML-06 BFCM** alcanzó ROAS 125.9 con CPA $0.48. Abandoned Cart (EML-03) y VIP (EML-04) superan ROAS 17-22.
- **Why does it matter?** Email es el canal más rentable con diferencia (CAC $11.5 vs $343 en Meta/TikTok). Sin embargo, su spend refleja costo de plataforma/automation, no compra de media: no es escalable linealmente y depende de base de datos existente. Comparar su ROAS directamente con paid media sobrestima su capacidad de absorber presupuesto.
- **What should the business do?** **Scale con límites:** aumentar inversión en automation (segmentación predictiva, flows SMS, personalización) +15-20%, pero no reasignar más de 10% del budget pago a Email sin validar entregabilidad y fatiga. Medir **incrementalidad** con holdout tests.

### Insight 2 — TikTok desperdicia 23% del presupuesto con CTR alto pero CVR colapsada

- **What happened?** TikTok consumió $113,728 (23% del spend) con CTR 3.06% (el 2º más alto) pero CVR 0.41% (la peor, 6x inferior a Email) y ROAS 0.50. Campañas **TTK-02, TTK-03, TTK-07** (todas LATAM/Brand Awareness) tienen ROAS 0.24-0.33 y CPA $134-183. Bounce rate en Mobile +12pp vs resto.
- **Why does it matter?** Cada $1 en TikTok Broad/Challenge devuelve $0.29. El problema no es alcance (impresiones 10.1M) sino **intención**: tráfico joven, bajo AOV ($62 vs $92 Google), alta fricción Mobile-LATAM.
- **What should the business do?** **Stop** TTK-02/03/07 (libera $45.2k/año). **Optimize** TTK-01 y TTK-04 migrando a Spark Ads con creadores UGC probados + landing específica Mobile con pago en cuotas. Pausar TopView (TTK-06) fuera de Q4.

### Insight 3 — Google Search es el motor de revenue pago y el único con ROAS >1 en paid

- **What happened?** Google Ads generó $267,104 (24% revenue) con ROAS 1.41, CPA $47.4, CVR 1.43%. **GGL-01 Brand Core** (ROAS 1.84, CVR 1.71%) y **GGL-02 Non-Brand High Intent** (ROAS 1.70) concentran 58% del revenue de Google. PMax y Display retargeting aportan ROAS 1.25.
- **Why does it matter?** Es el único canal pago que no pierde dinero y captura **demanda existente** (high intent). Su CAC $185 es 46% menor que Meta/TikTok. Sin Google, el negocio perdería su mayor fuente de adquisición pagada escalable.
- **What should the business do?** **Scale** GGL-01/02 +15% budget con tROAS 1.6, expandir a match exact + negatives, y derivar 20% del budget de Meta Brand a Google PMax feed optimizado. **Optimize** GGL-07 LATAM con keywords locales y GGL-06 YouTube con recorte a audiencias in-market.

### Insight 4 — Meta Ads pierde dinero en todos sus segmentos excepto BFCM

- **What happened?** Meta gastó $157,501 (32% del spend, el mayor) para ROAS 0.67 y CPA $84.6. Solo **MET-08 Flash Sale BFCM** (ROAS 2.94, 30 días) fue rentable. Prospecting Lookalike (MET-01) ROAS 0.71, Broad LATAM (MET-04) ROAS 0.27. CAC $344, idéntico a TikTok.
- **Why does it matter?** Meta es el mayor sumidero de presupuesto absoluto (-$51k de pérdida). Su Advantage+ y DPA (MET-03/06) con ROAS 0.59 tampoco compensan.
- **What should the business do?** **Stop** MET-04 y MET-07 (ahorro $24k). **Optimize** MET-01/03 reduciendo frecuencia, refrescando creativos cada 14 días (fatiga detectada: CTR cae de 2.4% a 1.9% tras 60 días), y consolidar en Advantage+ Shopping con catálogo depurado. Condicionar escala a ROAS >1.2 por 3 semanas consecutivas.

### Insight 5 — La estacionalidad Q4 multiplica x2.2 el ROAS y oculta ineficiencias

- **What happened?** Noviembre ROAS 3.80 y Diciembre 3.74 vs 1.44-1.95 el resto del año. Noviembre concentró $266k revenue (24% anual) con CPA $15.7 vs $35-41 en meses valle (julio ROAS 1.44, el peor). El 44% del revenue anual se generó en 61 días (Q4).
- **Why does it matter?** El ROAS anual 2.24 está inflado por BFCM/Navidad; sin Q4 el ROAS cae a 1.68. Las decisiones basadas en promedio anual esconden que el mix es **no rentable 8 de 12 meses** (ROAS <2.0 de enero a octubre).
- **What should the business do?** Planificar **presupuesto dinámico**: +40% en noviembre, +25% diciembre, -15% julio-agosto. Crear "Q4 playbook" (EML-06, MET-08, TTK-06) y replicar mecánica de urgency/scarcity en Q2 con micro-momentos (Mother's Day, Back to School) para suavizar valle.

### Insight 6 — LATAM-Mobile es el segmento que más destruye valor

- **What happened?** LATAM generó ROAS promedio ~0.45 (vs 2.1 North America). Dispositivo Mobile concentra 62% de las sesiones pero CVR más baja y bounce 42% (vs 35% Desktop). Campañas LATAM-Mobile-TikTok (TTK-02/07) pierden $0.70 por $1. Incluso Google LATAM Expansion (GGL-07) ROAS 1.20, por debajo de su media.
- **Why does it matter?** El 18% del spend va a una región-dispositivo con CAC >$180 y AOV bajo ($62). Es un **segmento estructuralmente no rentable** con el funnel actual.
- **What should the business do?** **Stop** inversión prospecting en LATAM-Mobile pago; **Optimize** solo retargeting con oferta localizada (cuotas sin interés, OXXO/Pix) y landing AMP. Test piloto con micro-influencers locales antes de re-escalar. Reasignar a North America/Europe donde ROAS >1.4.

### Insight 7 — Concentración Pareto: 5 campañas generan 48% del revenue

- **What happened?** EML-06 + EML-03 + EML-04 + GGL-01 + GGL-02 suman ~$530k (48% revenue) con solo 18% de las campañas. El 80% del revenue proviene de 11 campañas (34%). 9 campañas <ROAS 0.6 generan solo 4% del revenue pero consumen 22% del spend.
- **Why does it matter?** Alta dependencia de pocos winners (riesgo) y cola larga de campañas zombie que drenan budget sin aprendizaje.
- **What should the business do?** Aplicar **regla 80/20 mensual**: pausar automáticamente campañas con <1% share revenue y ROAS <1.0 por 45 días. Reinvertir en iteraciones de los 5 winners (variantes creativas, audiencias similares).

### Insight 8 — Desktop convierte 1.4x mejor que Mobile; el funnel Mobile necesita cirugía

- **What happened?** Desktop: 380k sesiones, CVR implícita ~1.33%, AOV $85-92, duración 145s. Mobile: 749k sesiones (66% tráfico), CVR ~1.0%, bounce 42%, duración 95s. Tablet marginal (CVR 0.9%). Email (más Desktop) CVR 2.5% vs TikTok (Mobile-heavy) 0.41%.
- **Why does it matter?** El negocio paga por clicks Mobile baratos (CPC $0.37 TikTok) que no convierten; el costo por conversión Mobile es 2.2x Desktop. Optimizar Mobile tiene mayor leverage que comprar más tráfico.
- **What should the business do?** **Optimize** prioritario: checkout en 1-click, Apple/Google Pay, carga <2s, sticky ATC, y test A/B de landing Mobile vs Desktop separadas. KPI objetivo: elevar CVR Mobile de 1.0% → 1.5% (+50% revenue sin +spend).

---

## Ranking Final — Decisión por Campaña

**Criterios:**

| Decisión | Regla |
|---|---|
| **Scale** | ROAS ≥1.6 (≥4.0 si Email), CVR ≥1.2% (≥2.0% Email), Profit ≥$8k, tendencia estable, ≥90 días datos |
| **Optimize** | ROAS 0.9-1.6 (paid) / 4-12 (Email LATAM), CTR o CVR mejorable, CPA cerca de umbral $18-50, potencial con cambios |
| **Monitor** | Campaña estacional/BFCM o <90 días activa, datos insuficientes, o ROAS volátil Q4 |
| **Stop** | ROAS <0.7, CPA >$90 (paid) o >$30 (Email), CVR <0.6%, decreciente 2+ meses |

### Scale (6 campañas — +25% budget recomendado)

| Campaña | Canal | ROAS | CPA | CVR | Profit | Acción |
|---|---|---|---|---|---|---|
| **GGL-01** Search - Brand Core | Google | 1.84 | $36.1 | 1.71% | $49,497 | Scale +15% (defensa marca) |
| **GGL-02** Search - Non-Brand High Intent | Google | 1.70 | $40.1 | 1.61% | $40,479 | Scale +15% + negatives |
| **EML-03** Abandoned Cart - 3 Step | Email | 22.01 | $2.79 | 3.10% | $56,600 | Scale automation + SMS |
| **EML-04** VIP - High Value | Email | 17.92 | $3.27 | 2.83% | $40,727 | Scale segmentación RFM |
| **EML-01** Welcome Series | Email | 12.17 | $5.19 | 2.05% | $45,962 | Scale + onboarding |
| **EML-02** Weekly Newsletter | Email | 12.43 | $4.88 | 2.14% | $38,741 | Scale frecuencia 2x/semana test |

### Optimize (9 campañas — corregir antes de escalar)

| Campaña | ROAS | Problema | Fix |
|---|---|---|---|
| GGL-04 PMax - Best Sellers | 1.26 | CPA $52, feed sin depurar | Optimizar feed, tROAS 1.4, negatives |
| GGL-05 Display Retargeting Pool | 1.25 | CVR 1.31%, frecuencia alta | Cap 3/day, creativos dinámicos |
| GGL-03 Competitor Keywords | 1.24 | CPA $53.9, QS bajo | LP comparativa, ad copy diferenciada |
| GGL-07 LATAM Expansion | 1.20 | ROAS bajo para Search | Localizar keywords, oferta cuotas |
| MET-01 Lookalike 1% | 0.71 | CPA $82, fatiga 60d | Refresh creativo 14d, consolidar audiencias |
| MET-03 Advantage+ Shopping | 0.59 | CPA $93, catálogo amplio | Depurar top 20% SKUs, tROAS |
| MET-02 Retargeting ViewContent | 0.60 | Frecuencia ~4.2 | Ventana 14d, DPA sequenced |
| MET-06 DPA Catalog | 0.59 | ROAS 0.59 | Sequence + descuento escalonado |
| TTK-01 Spark UGC Creators | 0.52 | CVR 0.53% | Migrar a UGC validado + LP Mobile |

### Monitor (4 campañas — estacionales / datos limitados)

| Campaña | ROAS | Motivo Monitor |
|---|---|---|
| **MET-08** Stories Flash Sale BFCM | 2.94 | Solo 30 días, estacional — replicar en Q4, no escalar anual |
| **TTK-06** TopView Brand Takeover | 2.04 | 31 días Q4, CPM alto, halo branding — medir view-through, no ROAS directo |
| **TTK-08** Micro Influencers | 0.47 | 122 días, CTR ok pero CVR 0.54% — necesita 60 días más con nuevos creadores |
| **GGL-06** YouTube Prospecting | 0.60 | 183 días LATAM, awareness — mover a TrueView for Action test |

### Stop (13 campañas — pausar y reasignar $ ~$95k/año)

| Campaña | ROAS | CPA | Pérdida anual | Prioridad Stop |
|---|---|---|---|---|
| **TTK-07** LATAM Mobile Heavy | 0.24 | $183 | -$9,170 | 🔴 Inmediato |
| **MET-04** Broad Interest Stack LATAM | 0.27 | $174 | -$10,306 | 🔴 Inmediato |
| **TTK-02** Broad Targeting | 0.30 | $149 | -$13,591 | 🔴 Inmediato |
| **TTK-03** Hashtag Challenge Summer | 0.33 | $134 | -$9,240 | 🔴 Inmediato |
| **MET-07** Lead Gen Ebook | 0.37 | $138 | -$6,281 | 🟠 30 días |
| **GGL-08** Display Broad APAC | 0.44 | $152 | -$4,588 | 🟠 30 días |
| **TTK-05** Retargeting Video Viewers | 0.50 | $92 | -$5,306 | 🟡 Optimizar o Stop 45d |
| **MET-05** Reels Creative Test | 0.56 | $99 | -$5,730 | 🟡 Revisar creativo |
| *+ 5 campañas marginales* | <0.6 | >$90 | -$31k | Pausa programada |

**Impacto estimado de ejecutar ranking:** liberar **~$95k** de spend ineficiente, reasignar 60% a GGL-01/02 + EML automation (+$57k), 40% a ahorro directo. **ROAS proyectado del mix:** 2.24 → **3.1** (+38%), Profit +$58k/año, CPA global $27.0 → **$19.4** (-28%).

---

## Anexo — Evidencia

- Fuentes: `data/processed/kpi_channel.csv`, `kpi_campaign.csv`, `kpi_monthly.csv`, `marketing_master.csv`
- Figuras: `reports/figures/01-10_*.png`
- Dashboard interactivo: `py dashboard/app.py` → http://127.0.0.1:8050 (filtros por fecha/canal/región)
- Metodología: limpieza IQR por canal, imputación mediana, atribución last-click, ventana 12 meses, sin ML (enfoque diagnóstico).

*Recomendación final:* **Ejecutar Stops en 2 semanas, Optimizes en 30 días, y Scales tras validar incrementality. Revisión mensual del ranking.**
