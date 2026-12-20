# Methodology
Pipeline: raw CSVs -> cleaning (canonical city/category, date parsing, range checks, exact-duplicate removal, IQR outlier *flags*) -> EDA -> city and competitor tables -> assumption-based financial scenarios -> charts and PDF reports. Run `python src/main.py`.

**Data status.** `hotels.csv` / `restaurants.csv` are SYNTHETIC test records (column `is_synthetic`); nothing derived from them describes the real market. `tourism_statistics.csv` and `external/official_statistics.csv` are hand-transcribed public figures (see `source_register.csv`). `property_prices.csv` is empty (no data found). Financial results are scenarios built from stated assumptions, not observations.
Replace the raw files with real listings (same columns, `is_synthetic=False`) and rerun.
