# Pakistan Hospitality – Data Analytics

Descriptive analytics and financial-scenario reporting for the Pakistan hospitality sector. Built as a reproducible pipeline (raw -> clean -> EDA -> city/competitor -> financial scenarios -> charts + PDF reports).

> **Data status.** Business-level records are **SYNTHETIC test data** (`is_synthetic=True`) and say nothing about the real market. Real figures are limited to tourism arrivals and hand-transcribed official statistics (`data/external/official_statistics.csv`, see `documentation/source_register.csv`). `property_prices.csv` is empty. Financial outputs are **assumption-based scenarios**, not observations.

## Quick start

```bash
source ~/ml_env/bin/activate
pip install pandas numpy scipy scikit-learn matplotlib seaborn joblib
python src/main.py
```

## Pipeline (what `main.py` does)

1. **Load** raw CSVs (`src/data_collection.py`) — hotels, restaurants, tourism stats, property prices, official stats.
2. **Clean** (`src/data_cleaning.py`) — canonicalise city/category, parse mixed dates, range-check lat/long & ratings, remove exact duplicates, flag price outliers (IQR, kept), report missingness (no imputation). Writes `data/processed/cleaned_hospitality.csv` + `documentation/data_quality_report.md`.
3. **EDA** (`src/eda.py`) — category summary, arrivals growth, rating/review/price correlations (on synthetic data, by construction).
4. **City comparison** (`src/city_analysis.py`) — joins synthetic business aggregates with real official metrics (`real_*`). Writes `city_market_data.csv`.
5. **Competitor view** (`src/competitor_analysis.py`) — counts/share by city x category (synthetic; labelled). Writes `competitor_analysis.csv`.
6. **Financial scenarios** (`src/financial_analysis.py`) — assumption-based annual pre-tax model (no ramp-up) for cloud kitchen / hotel / seasonal lodge across stress-conservative-base-optimistic cases. Writes `financial_analysis.csv`.
7. **Visualise & report** (`src/visualization.py`) — 6 charts + 4 PDF reports.

## Outputs

| Output | Path |
|---|---|
| Cleaned data | `data/processed/cleaned_hospitality.csv` |
| City market table | `data/processed/city_market_data.csv` |
| Competitor table | `data/processed/competitor_analysis.csv` |
| Financial scenarios | `data/processed/financial_analysis.csv` |
| Charts (6) | `visualizations/*.png` |
| Reports (4 PDFs) | `reports/executive_summary.pdf`, `market_research_report.pdf`, `data_analytics_report.pdf`, `investment_recommendations.pdf` |
| Data quality | `documentation/data_quality_report.md` |
| Methodology / sources | `documentation/methodology.md`, `documentation/source_register.csv`, `documentation/data_dictionary.csv` |

## Key results (current run)

- **Coverage (synthetic):** 706 rows, 10 cities, 9 categories; 100% synthetic; 2.0% city missing, 6.7% rating missing, 3.1% review_count missing; 6 price outliers flagged (kept).
- **Real context:** inbound arrivals 2,182,905 (2024) -> 2,290,856 (2025). Official city stats included where available (e.g., Lahore 13m pop / 4,000 hotel rooms / 75% 4-5* occupancy; Karachi wedding-sector value PKR 33bn; Airbnb/Booking signals for Karachi/Islamabad/Murree).
- **Base-case scenarios (assumption-based):**

| Business | Op. profit (PKR) | Margin | Payback (yrs) | NPV @20% (PKR) |
|---|---:|---:|---:|---:|
| Cloud kitchen | 5,234,400 | 13.5% | 1.15 | +5.03m |
| Hotel | 7,003,000 | 3.5% | 35.7 | -220.6m |
| Seasonal lodge | 3,827,550 | 24.7% | 11.76 | -28.95m |

## Assumptions & limitations
- Business rows are synthetic; counts/prices/ratings must not be read as market reality.
- Financial model: annual, pre-tax, no ramp-up, fixed cost/cogs/variable ratios per concept (see `src/financial_analysis.py`); discount rate 20%.
- Missing values reported, not imputed. Outliers flagged, not removed.
- `property_prices.csv` empty — no property-cost layer.

## Refresh with real data
Drop real listings into `data/raw/` with the same columns and `is_synthetic=False`, add a property-price source, then rerun `python src/main.py`. The pipeline and reports regenerate automatically.
