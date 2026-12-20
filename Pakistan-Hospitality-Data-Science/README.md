# Pakistan Hospitality – Data Science

Decision-support modelling for the Pakistan hospitality sector: demand baselines, business segmentation, and an investment-scoring rubric — built with **honest model gating** (we do not train models that the data cannot support).

> **Data status.** Business-level rows are **SYNTHETIC**; no observed revenue or risk labels exist. The only real series is Lahore comparable-hotel ADR/occupancy (8 annual points). All outputs are for pipeline validation / decision support, **not** evidence about the real market.

## Quick start

```bash
source ~/ml_env/bin/activate
pip install pandas numpy scipy scikit-learn matplotlib seaborn joblib
python src/main.py
```

Runs standalone using `data/input/` (shipped). Run the Analytics project first only if you want to refresh upstream inputs.

## Pipeline (what `main.py` does)

1. **Load & split** (`src/data_preprocessing.py`) — loads cleaned hospitality, tourism, hotel pricing, opportunity matrix; 75/25 split (seed 42).
2. **Feature engineering** (`src/feature_engineering.py`) — log price/reviews, rating-missing flag, city/category competition counts & share, lodging/food/events grouping. Real Lahore series extracted for forecasting.
3. **Revenue prediction** (`src/revenue_prediction.py`) — **GATED**. Trains only if a real (non-synthetic) observed `revenue` target with >=100 rows exists. Otherwise records `NOT TRAINED` with reason (no fabricated model).
4. **Demand forecasting** (`src/demand_forecasting.py`) — baselines (`naive`, `mean`, `drift`) on Lahore ADR/occupancy (real, n=8). Rolling-origin 1-step backtest (min_train=4, 4 test points). ARIMA/SARIMA/Prophet intentionally **not** used (annual, n=8, structural break). Bands = +/- backtest RMSE (indicative).
5. **Clustering** (`src/business_clustering.py`) — KMeans (k=2..8) on scaled features; selects by train silhouette, reports test + noise-only reference silhouette. Input is synthetic -> pipeline test only.
6. **Investment risk/scoring** (`src/investment_risk.py`) — no risk label => **no classifier**. Transparent analyst rubric (weighted criteria) + 10k Dirichlet weight-sensitivity draws (rank stability). Decision support, not prediction.
7. **Explainability** (`src/explainability.py`) — drop-one rank-correlation influence of rubric criteria (NOT ML feature importance / not SHAP, since no supervised model is trained by default).
8. **Evaluation & reports** (`src/model_evaluation.py`) — consolidated comparison + 3 PDF reports.

## Outputs

| Output | Path |
|---|---|
| Features / splits | `data/processed/features.csv`, `training_data.csv`, `testing_data.csv` |
| Forecasts | `outputs/demand_forecasts.csv` |
| Segments | `outputs/business_segments.csv` |
| Investment scores | `outputs/investment_scores.csv` |
| Model comparison | `outputs/model_comparison.csv` |
| Criterion influence | `outputs/feature_importance.csv` |
| Charts (5) | `outputs/visualizations/*.png` |
| Models / metadata | `models/clustering_model.joblib`, `models/preprocessor.joblib`, `models/demand_model.joblib`, `models/model_metadata.json` |
| Reports | `reports/model_evaluation_report.pdf`, `reports/data_science_report.pdf`, `reports/prediction_analysis.pdf`, `reports/limitations_and_risks.md` |

## Results (current run)

- **Revenue model:** NOT TRAINED — `no observed revenue column in the data (financial scenarios are formulas, not observations)`.
- **Risk classifier:** NOT TRAINED — no independent risk label.
- **Demand backtest (Lahore, 4 test points, MAE / RMSE / MAPE):**

| Series | naive | mean | drift |
|---|---:|---:|---:|
| Occupancy (%) | 7.00 / 8.92 / 12.8% | 8.28 / 11.49 / 18.7% | 11.84 / 13.81 / 22.7% |
| ADR (USD) | 14.25 / 17.01 / 21.3% | 19.08 / 24.80 / 27.9% | 14.74 / 16.94 / 22.8% |

*No method should be preferred on 4 points; forecasts are indicative only (naive carry-forward shown with +/-RMSE band).*

- **Clustering (synthetic):** k=2, silhouette train 0.456 / test 0.471; noise-only reference 0.341. High silhouette here is **not** evidence of real structure.
- **Investment rubric (top, by composite score; sensitivity-aware):** Lahore Cloud Kitchen (3.37, rank1 share 87.7%), then Karachi/Islamabad Cloud Kitchen, Lahore Hotel — *rubric scores, not predictions*.

## Model governance / limitations
- Gated training: revenue model refuses to train on synthetic/missing-target data (by design).
- No leakage-prone target used; clustering is unsupervised on synthetic features.
- Small-n time series (8 annual points, COVID shock, basis change) — no seasonal/complex model claimed.
- Full limitations: `reports/limitations_and_risks.md`. Reproducibility: seed 42, metadata in `models/model_metadata.json`.

## Upgrade path (real data)
1. Provide observed `revenue` (and optionally outcome/risk labels) per business (`is_synthetic=False`, >=100 rows) -> revenue model trains automatically.
2. Add monthly demand series per city/segment -> enables SARIMA/Prophet with proper holdout.
3. Calibrate rubric weights against realised outcomes; add cost/property data.
