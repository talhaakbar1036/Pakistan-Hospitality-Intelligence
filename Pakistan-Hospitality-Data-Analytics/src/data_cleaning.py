import numpy as np, pandas as pd
from data_collection import PROC, DOC

CITY = {"khi": "Karachi", "lhr": "Lahore", "isb": "Islamabad", "islamabd": "Islamabad", "pindi": "Rawalpindi",
        "lyallpur": "Faisalabad", "mingora": "Swat", "karimabad": "Hunza"}
CAT = [("guest", "Guest House"), ("hotel", "Hotel"), ("resort", "Resort"), ("glamp", "Glamping"), ("camping", "Glamping"),
       ("cafe", "Cafe"), ("café", "Cafe"), ("coffee", "Cafe"), ("fast", "Fast Food"), ("cloud", "Cloud Kitchen"),
       ("dark", "Cloud Kitchen"), ("wedding", "Wedding Hall"), ("marriage", "Wedding Hall"), ("banquet", "Wedding Hall"),
       ("restaurant", "Restaurant")]
LODGING = {"Hotel", "Guest House", "Resort", "Glamping"}

def canon_city(x):
    if pd.isna(x): return np.nan
    k = str(x).strip().lower()
    return CITY.get(k, k.title())

def canon_cat(x):
    k = str(x).lower()
    return next((v for kw, v in CAT if kw in k), np.nan)

def clean(hotels, restaurants):
    df = pd.concat([hotels.assign(source="hotels"), restaurants.assign(source="restaurants")], ignore_index=True)
    n0 = len(df)
    df["city"], df["category"] = df["city"].map(canon_city), df["category"].map(canon_cat)
    df["rating_raw"] = df["rating"]
    df["rating"] = df["rating"].where(df["rating"].between(1, 5))
    df["scraped_date"] = pd.to_datetime(df["scraped_date"], format="mixed", dayfirst=True, errors="coerce")
    ok = df.latitude.between(23, 37.5) & df.longitude.between(60, 78)
    df.loc[~ok, ["latitude", "longitude"]] = np.nan
    df = df.drop_duplicates(subset=[c for c in df.columns if c != "rating_raw"]).reset_index(drop=True)
    df["is_lodging"] = df["category"].isin(LODGING).astype(int)
    df["price_pkr"] = df["room_price_pkr"].where(df.is_lodging == 1, df["avg_meal_price_pkr"])
    q = df.groupby("category")["price_pkr"].transform
    q1, q3 = q(lambda s: s.quantile(.25)), q(lambda s: s.quantile(.75))
    df["price_outlier"] = (df.price_pkr > q3 + 3 * (q3 - q1)) | (df.price_pkr < q1 - 3 * (q3 - q1))   # flagged, not removed
    keep = ["business_id", "business_name", "category", "city", "latitude", "longitude", "rating", "review_count", "price_pkr",
            "is_lodging", "price_outlier", "scraped_date", "is_synthetic", "rating_raw", "source"]
    out = df[keep]
    miss = out.isna().mean().mul(100).round(1)
    DOC.mkdir(exist_ok=True)
    (DOC / "data_quality_report.md").write_text(
        f"# Data quality report\n\nRows in: {n0}; exact duplicates removed: {n0 - len(out)}; rows out: {len(out)}.\n"
        f"Synthetic share: {out.is_synthetic.mean():.0%}. Price outliers flagged (kept): {int(out.price_outlier.sum())}.\n"
        f"Invalid ratings set to NaN: {int((out.rating_raw.notna() & out.rating.isna()).sum())}.\n\n## Missing % by column\n"
        + "\n".join(f"- {c}: {v}%" for c, v in miss.items()) + "\n\nMissing values are reported, not imputed.\n")
    PROC.mkdir(exist_ok=True)
    out.to_csv(PROC / "cleaned_hospitality.csv", index=False)
    return out
