import pandas as pd
from data_collection import PROC

def city_table(df, official):
    g = df.dropna(subset=["city"]).groupby("city").agg(businesses_SYNTHETIC=("business_id", "size"),
        median_price_SYNTHETIC=("price_pkr", "median"), mean_rating_SYNTHETIC=("rating", "mean")).round(2)
    real = official[official.scope.isin(g.index)].pivot_table(index="scope", columns="metric", values="value", aggfunc="first")
    out = g.join(real.add_prefix("real_")).reset_index().rename(columns={"index": "city"})
    out.to_csv(PROC / "city_market_data.csv", index=False)
    return out
