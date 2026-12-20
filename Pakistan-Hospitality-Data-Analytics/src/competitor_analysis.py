import pandas as pd
from data_collection import PROC

def competitors(df):
    d = df.dropna(subset=["city"])
    g = d.groupby(["city", "category"]).agg(competitors=("business_id", "size"), avg_rating=("rating", "mean"),
                                            median_price=("price_pkr", "median")).round(2).reset_index()
    g["share_of_city"] = (g.competitors / g.groupby("city").competitors.transform("sum")).round(3)
    g["is_synthetic"] = True
    g.to_csv(PROC / "competitor_analysis.csv", index=False)
    return g
