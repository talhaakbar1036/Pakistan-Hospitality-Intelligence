# Limitations and risks
- **Synthetic business data**: all business-level rows are generated test records; models trained on them learn the generator, not the market.
- **No revenue target**: revenue prediction is gated and will not train until real observed revenue (>=100 non-synthetic rows) is provided. No `revenue_predictions.csv` / `revenue_model.joblib` appear until then.
- **No risk label**: no risk classifier; `investment_scores.csv` is an analyst-rubric score with weight sensitivity, not a prediction. Rubric inputs are subjective.
- **Tiny time series**: Lahore ADR/occupancy has 8 annual points with a 2020-21 shock and a calendar->fiscal basis change; backtest has 4 test points. ARIMA/SARIMA/Prophet are not justified. Forecast bands are crude.
- **Generalisation**: Lahore comparable key hotels do not represent other cities or segments.
- **Silhouette caveat**: random-noise features alone reach ~0.35, so clustering scores here are not evidence of structure.
- Correlation is not causation; nothing is deployed or live.
