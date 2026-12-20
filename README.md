# Pakistan Hospitality – Analytics & Data Science Portfolio

A two-project, end-to-end **hospitality market analytics and decision-support** workspace for Pakistan (focus cities: Karachi, Lahore, Islamabad, Rawalpindi, Faisalabad, Swat, Hunza, Skardu, Murree, Peshawar). It is structured the way a real analytics team would deliver: reproducible pipelines, documented assumptions, auditable outputs, and explicit data-quality/limitation disclosures.

> **Data status (read first).** Business-level records (hotels/restaurants) are **SYNTHETIC test data** (`is_synthetic=True`) used to validate the pipeline end-to-end. They **do not** describe the real market. The only real business series is Lahore comparable-hotel ADR/occupancy (8 annual points, Colliers/industry reports). Tourism/official statistics are hand-transcribed public figures (see `Pakistan-Hospitality-Data-Analytics/documentation/source_register.csv`). `property_prices.csv` is empty (no source found). Financial results are **assumption-based scenarios**, not observations. Nothing in this repo is a live forecast or a claim about real businesses.

## Projects

| Project | Role | What it delivers |
|---|---|---|
| [`Pakistan-Hospitality-Data-Analytics/`](Pakistan-Hospitality-Data-Analytics/) | Descriptive analytics & market/financial reporting | Cleaned dataset, data-quality report, city & competitor views, scenario financial model, 6 charts, 4 PDF reports |
| [`Pakistan-Hospitality-Data-Science/`](Pakistan-Hospitality-Data-Science/) | Predictive/decision-support modelling | Feature set, demand baselines (real series), business segmentation, investment scoring (rubric) with sensitivity, model evaluation, 5 charts, 3 PDF reports + model artifacts |

## Reproduce (recommended)

```bash
source ~/ml_env/bin/activate
# 1) Analytics (builds cleaned data + reports)
cd Pakistan-Hospitality-Data-Analytics && python src/main.py
# 2) Data Science (consumes analytics-style inputs shipped in data/input)
cd ../Pakistan-Hospitality-Data-Science && python src/main.py
```

Dependencies: `pandas numpy scipy scikit-learn matplotlib seaborn joblib` (Python 3.10+). The Data Science project ships its own `data/input/` so it runs standalone; run Analytics first only if you want to regenerate the upstream cleaned data.

## What was produced (this run)

### Analytics (synthetic business layer + real context)
- 706 cleaned business rows (100% synthetic), 10 cities, 9 categories; 12 exact duplicates removed, 6 price outliers flagged (kept), 4 invalid ratings nullified.
- Real context preserved: inbound arrivals 2,182,905 (2024) -> 2,290,856 (2025) (+4.9% reported); city-level official stats (population, listings/ADR/occupancy where available) joined as `real_*` columns.
- Assumption-based base-case scenarios (annual, pre-tax, no ramp-up):

| Business | Revenue (PKR) | Operating profit (PKR) | Margin | ROI | Payback (yrs) | NPV @20% (PKR) |
|---|---:|---:|---:|---:|---:|---:|
| Cloud kitchen | 38,880,000 | 5,234,400 | 13.5% | 87.2% | 1.15 | +5.03m |
| Hotel | 199,290,000 | 7,003,000 | 3.5% | 2.8% | 35.7 | -220.6m |
| Seasonal lodge | 15,503,400 | 3,827,550 | 24.7% | 8.5% | 11.76 | -28.95m |

*Scenarios are illustrative math over stated assumptions, not observed performance.*

### Data Science (honest modelling)
- **Revenue prediction:** NOT TRAINED (gated) — no observed revenue column and data is synthetic. No model artifact is emitted by design.
- **Demand forecasting (real series, Lahore ADR/occupancy, n=8 annual):** naive/mean/drift baselines with rolling-origin 1-step backtest (4 test points). Forecasts are **indicative, not validated**; ARIMA/SARIMA/Prophet intentionally not used (too few annual points / structural break).
- **Clustering (synthetic):** k=2 selected (silhouette train 0.456 / test 0.472) but a noise-only reference reaches 0.341 -> **not evidence of real market structure** (pipeline validation only).
- **Investment scoring:** transparent analyst rubric (demand/revenue/cost/risk/competition/seasonality/data-confidence) with 10k weight-sensitivity draws — **decision support, not a prediction**. Top-ranked (by rubric, given current inputs): Lahore / Cloud Kitchen.

## Deliverable map

- Analytics reports: `Pakistan-Hospitality-Data-Analytics/reports/` (executive summary, market research, data analytics, investment recommendations)
- Analytics figures: `Pakistan-Hospitality-Data-Analytics/visualizations/`
- DS reports: `Pakistan-Hospitality-Data-Science/reports/` (model evaluation, data science report, prediction analysis) + `limitations_and_risks.md`
- DS figures/models: `Pakistan-Hospitality-Data-Science/outputs/visualizations/`, `Pakistan-Hospitality-Data-Science/models/model_metadata.json`

## How to take this to production-grade (real market)

1. Replace synthetic business rows with licensed/API-sourced listings (keep schema, set `is_synthetic=False`) including observed revenue/occupancy where possible.
2. Add real cost inputs (rent, utilities, staffing, tax) per city and a property-price source.
3. Re-run pipelines; the revenue model will auto-train only when a real target with >=100 non-synthetic rows exists (by design gate).
4. Extend the demand series (monthly) before using ARIMA/Prophet; validate on a proper holdout.
5. Treat investment scores as a prioritisation rubric to be calibrated against field due diligence, not as a predictor.

## Governance & notes
- No secrets, no PII. All claims traceable to `data/` or to explicitly labelled assumptions.
- Reproducible: fixed seed (42), pinned-style metadata in `models/model_metadata.json`.
- Built to be rerun: `python src/main.py` in each project regenerates outputs.

---

## Repository layout (this folder)

```
Pakistan-Hospitality-Intelligence/
├── Pakistan-Hospitality-Data-Analytics/
│   ├── data/
│   ├── src/
│   ├── reports/            (PDF + DOCX easy-read)
│   └── visualizations/
├── Pakistan-Hospitality-Data-Science/
│   ├── data/
│   ├── src/
│   ├── models/
│   ├── outputs/            (CSV + visualizations)
│   └── reports/            (PDF + DOCX easy-read)
├── documentation/          (consolidated: methodology, sources, quality, limitations)
├── README.md
├── LICENSE
└── requirements.txt
```

*Note: `notebooks/` also exist under each project for step-by-step exploration.*
