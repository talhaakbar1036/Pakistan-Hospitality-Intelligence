# Executive Brief – Pakistan Hospitality (Analytics & Data Science)

**Date:** 2026-12-20  
**Prepared by:** Data Analytics & Data Science team (automated, reproducible pipeline)  
**Scope:** Karachi, Lahore, Islamabad, Rawalpindi, Faisalabad, Swat, Hunza, Skardu, Murree, Peshawar

## 1) Data posture (governs every conclusion)

| Layer | Status | Use |
|---|---|---|
| Business listings (hotels/restaurants, 706 rows) | **SYNTHETIC test data** (`is_synthetic=True`) | Pipeline validation only — **not** market evidence |
| Tourism arrivals | Real, reported (hand-transcribed) | Context only |
| City official stats (population, rooms, listings, ADR/occupancy samples) | Real, reported (hand-transcribed) | Context; sparse by city |
| Lahore comparable-hotel ADR/occupancy | Real (8 annual points, 2017–FY2024) | Only real time series; small-n |
| Property prices | **Missing** (empty) | Gap |
| Revenue / risk labels | **Missing** | Blocks supervised ML |

**Implication:** No finding below should be read as a claim about real businesses or real returns. Outputs are decision-support scaffolding to be re-run on real data.

## 2) What the data supports (descriptive, real context)
- Inbound arrivals (reported): **2,182,905 (2024) → 2,290,856 (2025, +4.9%)** — directionally positive demand signal.
- Lahore: ~13.0m population, ~4,000 hotel rooms, 4–5★ occupancy ~75% (reported). Karachi wedding-sector value ~PKR 33bn (reported). Airbnb/Booking signals: Karachi 337 active listings (ADR ~$74, occ 29.2%), Islamabad 860 (ADR $57, occ 23.8%), Murree 206 Booking listings. Other cities sparse.
- Competition counts/prices/ratings in this repo are **synthetic** (pipeline demo) — not market density.

## 3) Financial scenarios (assumption-based, NOT observed)
Annual, pre-tax, no ramp-up; discount rate 20%. Illustrative math over stated assumptions (`src/financial_analysis.py`).

| Concept | Base revenue | Base op. profit | Margin | ROI | Payback | NPV @20% | Read |
|---|---:|---:|---:|---:|---:|---:|---|
| Cloud kitchen | PKR 38.9m | PKR 5.23m | 13.5% | 87.2% | 1.15 yr | +PKR 5.0m | Only case NPV-positive under base assumptions; highly assumption-sensitive |
| Hotel | PKR 199.3m | PKR 7.00m | 3.5% | 2.8% | 35.7 yr | -PKR 220.6m | Capital-heavy; base case does not recover cost of capital |
| Seasonal lodge | PKR 15.5m | PKR 3.83m | 24.7% | 8.5% | 11.8 yr | -PKR 29.0m | Margin decent but seasonality/capex drag NPV negative |

**Decision:** treat as hypotheses. Do not invest on these numbers without field-validated unit economics.

## 4) Data science (honest, gated)
- **Revenue prediction:** NOT TRAINED — no observed revenue target; synthetic rows (model gated by design). No artifact emitted.
- **Demand forecast (Lahore ADR/occ, n=8):** naive/mean/drift baselines; rolling-origin 1-step backtest (4 test points). Naive is lowest-error on occupancy; no method defensible on 4 points. Forecasts = indicative carry-forward ± RMSE (not prediction intervals). ARIMA/SARIMA/Prophet **not** used (insufficient/annual/broken series).
- **Segmentation (synthetic):** k=2, silhouette train 0.456 / test 0.471, but noise-only reference 0.341 ⇒ **not** evidence of real structure.
- **Investment scoring (rubric, not ML):** weighted criteria + 10k weight-sensitivity draws. Top (current inputs): Lahore cloud kitchen (score 3.37, rank-1 share 87.7%), then Karachi/Islamabad cloud kitchens. Use as a prioritisation shortlist for due diligence only.

## 5) Recommendations (what to do next)
1. **Acquire real data** (licensed/API listings + observed revenue/occupancy/costs) before any investment decision.
2. **Field-validate** the cloud-kitchen hypothesis in Lahore (unit economics, delivery density, rent, regulation).
3. **Do not** underwrite hotel/lodge on base case; requires verified occupancy, ADR, and capex.
4. **Build the data foundation**: monthly demand series per city, property/rent costs, labelled outcomes → then retrain (revenue model auto-gates on real target >=100 rows).
5. **Governance**: keep `is_synthetic` flagging, source register, and limitation notes in every deliverable.

## 6) Deliverables
- Analytics: `Pakistan-Hospitality-Data-Analytics/reports/` (4 PDFs) + `visualizations/` + `data/processed/`
- Data Science: `Pakistan-Hospitality-Data-Science/reports/` (3 PDFs + limitations) + `outputs/` + `models/`
- Reproduce: `source ~/ml_env/bin/activate && python src/main.py` in each project.
