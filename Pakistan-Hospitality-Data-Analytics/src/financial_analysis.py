"""ASSUMPTION-BASED scenarios (PKR, annual, pre-tax, no ramp-up). Not observations."""
import numpy as np, pandas as pd
from data_collection import PROC

# business: (capital, fixed_costs, cogs_ratio, other_variable_ratio, horizon_years); scenario -> revenue
BIZ = {"cloud_kitchen": (6e6, 9.54e6, .35, .27, 3, {"stress": 12.96e6, "conservative": 25.92e6, "base": 38.88e6, "optimistic": 64.8e6}),
       "hotel": (250e6, 132.5e6, .12, .18, 10, {"conservative": 166.075e6, "base": 199.29e6, "optimistic": 225.862e6}),
       "seasonal_lodge": (45e6, 7.8e6, .10, .15, 10, {"conservative": 11.5236e6, "base": 15.5034e6, "optimistic": 18.0792e6})}
RATE = .20

def evaluate():
    rows = []
    for b, (cap, fixed, cg, ov, H, sc) in BIZ.items():
        for s, rev in sc.items():
            op = rev * (1 - cg - ov) - fixed
            rows.append(dict(business=b, scenario=s, capital_pkr=cap, revenue=rev, operating_profit=op, margin=op / rev,
                             roi=op / cap, payback_years=cap / op if op > 0 else np.inf,
                             npv=-cap + sum(op / (1 + RATE) ** t for t in range(1, H + 1)),
                             break_even_revenue=fixed / (1 - cg - ov), data_status="ASSUMPTION-BASED SCENARIO"))
    out = pd.DataFrame(rows)
    out.to_csv(PROC / "financial_analysis.csv", index=False)
    return out
