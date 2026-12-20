import pandas as pd

def summarize(df, tourism):
    cat = df.groupby("category").agg(n=("business_id", "size"), median_price=("price_pkr", "median"),
                                     mean_rating=("rating", "mean"), missing_rating=("rating", lambda s: s.isna().mean())).round(2)
    t = tourism[tourism.metric == "inbound_arrivals_total"].set_index("year")["value"]
    growth = (t.iloc[-1] / t.iloc[0] - 1) * 100 if len(t) > 1 else float("nan")
    return {"by_category": cat, "arrivals": t, "arrivals_growth_pct": growth,
            "corr": df[["rating", "review_count", "price_pkr"]].corr().round(2)}
