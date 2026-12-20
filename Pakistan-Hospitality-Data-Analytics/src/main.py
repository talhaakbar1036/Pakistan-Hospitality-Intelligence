"""python src/main.py  - runs the whole pipeline and writes processed data, charts and PDF reports."""
from data_collection import load_raw, REP
from data_cleaning import clean
from eda import summarize
from city_analysis import city_table
from competitor_analysis import competitors
from financial_analysis import evaluate
from visualization import charts, text_pdf

BANNER = ("IMPORTANT DATA WARNING: The business listings (hotels/restaurants) are SYNTHETIC test data. "
          "They do NOT represent real businesses or the real market. Real numbers used are only: tourism arrivals "
          "and the official city statistics. Financial numbers are ASSUMPTION-BASED scenarios (estimates), not real results.")

def main():
    raw = load_raw(); df = clean(raw["hotels"], raw["restaurants"]); e = summarize(df, raw["tourism_statistics"])
    city = city_table(df, raw["official"]); comp = competitors(df); fin = evaluate()
    charts(df, city, comp, raw["tourism_statistics"], fin); REP.mkdir(exist_ok=True)
    base = fin[fin.scenario == "base"]
    arr = e["arrivals"]

    def fmt_money(x):
        return f"PKR {x/1e6:.2f} million"
    fin_lines = []
    for r in base.itertuples():
        fin_lines.append(f"- {r.business.replace('_',' ').title()}: yearly operating profit {fmt_money(r.operating_profit)}, "
                         f"profit margin {r.margin*100:.1f}%, payback {r.payback_years:.1f} years, NPV @20% {fmt_money(r.npv)}.")
    fin_txt = "\n".join(fin_lines)

    text_pdf(REP / "executive_summary.pdf", "Executive Summary (Easy Read)", [BANNER,
        "WHAT THIS REPORT IS: A simple overview of the Pakistan hospitality project (hotels, restaurants, cloud kitchens, lodges).",
        "WHAT DATA WE USED: 706 business rows (all synthetic/test) across 10 cities and 9 categories. Real context used: tourism arrivals and official city statistics (where available).",
        f"REAL DEMAND SIGNAL (tourism): Inbound arrivals went from {arr.iloc[0]:,.0f} (2024) to {arr.iloc[-1]:,.0f} (2025) = {e['arrivals_growth_pct']:+.1f}% (reported).",
        "FINANCIAL RESULTS (BASE CASE, ASSUMPTION-BASED - NOT REAL):\n" + fin_txt,
        "WHAT THIS MEANS (plain language): Only the cloud kitchen shows a positive NPV under our assumptions. The hotel and seasonal lodge do NOT recover the cost of capital in the base case. These are estimates, not real performance.",
        "WHAT TO DO NEXT: 1) Replace synthetic data with real business listings/revenue. 2) Confirm real costs (rent, staff, utilities). 3) Re-run this pipeline. 4) Do field checks before any investment."])

    text_pdf(REP / "market_research_report.pdf", "Market Research Report (Easy Read)", [BANNER,
        "PURPOSE: Show the market context and where the data is real vs synthetic.",
        "REAL MARKET CONTEXT: Tourism arrivals increased 2,182,905 (2024) to 2,290,856 (2025). City official stats (real, where available) are in data/processed/city_market_data.csv (columns starting with real_). Examples: Lahore ~13,000,000 population, ~4,000 hotel rooms, 75% (4-5 star) occupancy; Karachi wedding sector value ~PKR 33bn; Islamabad 860 Airbnb listings (ADR USD 57, occ 23.8%); Karachi 337 Airbnb listings (ADR USD 74, occ 29.2%); Murree 206 Booking.com listings.",
        "SYNTHETIC (TEST) LAYER: Business counts, prices, ratings and competitor counts come from synthetic test data. They are useful to test the pipeline, but they MUST NOT be used as real market size or real competition.",
        "GAPS (missing data): No real business-level revenue. No property price data (property_prices.csv is empty). Many cities have only partial official stats.",
        "RECOMMENDATION: Buy/collect licensed real listings + real occupancy/revenue + real rent/cost data, then rerun."])

    text_pdf(REP / "data_analytics_report.pdf", "Data Analytics Report (Easy Read)", [BANNER,
        "PURPOSE: Explain what the cleaned data shows (remember: business rows are synthetic).",
        "DATA QUALITY SUMMARY: 718 rows in -> 706 after removing 12 exact duplicates. 100% synthetic. 6 price outliers flagged (kept). 4 invalid ratings set to missing. Missing values were reported, not guessed/filled.",
        "CATEGORY SUMMARY (SYNTHETIC - for pipeline demo):\n" + e["by_category"].to_string(),
        "RELATIONSHIPS (SYNTHETIC): Correlation between rating, review_count, price_pkr is near zero by construction:\n" + e["corr"].to_string(),
        "HOW TO READ THIS: The tables prove the cleaning/analysis works. They do NOT describe real customer behavior. See documentation/methodology.md and documentation/data_quality_report.md for full detail."])

    text_pdf(REP / "investment_recommendations.pdf", "Investment Recommendations (Easy Read)", [BANNER,
        "BOTTOM LINE (honest): The available data is NOT strong enough to make a confident real-world investment decision. Business data is synthetic and costs are assumptions.",
        "SCENARIO RESULTS (ASSUMPTION-BASED, base case):\n" + fin_txt,
        "RANKING (under assumptions only): 1) Cloud kitchen - best on payback/NPV in our model, BUT verify real demand, rent, delivery costs. 2) Seasonal lodge - good margin but slow payback and negative NPV; very seasonal risk. 3) Hotel - large capital, thin margin, negative NPV in base case; needs proven occupancy/ADR.",
        "CONFIDENCE: LOW for real-market decisions (because inputs are synthetic/assumed). MEDIUM for using this as a planning template.",
        "NEXT STEPS (action list): 1) Get real listings + real revenue/occupancy. 2) Get real rent/property costs per city. 3) Validate unit economics on the ground. 4) Re-run the model. 5) Only then decide investment size."])
    print("Done.")

if __name__ == "__main__":
    main()
