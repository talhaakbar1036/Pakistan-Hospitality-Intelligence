import textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages
from data_collection import VIZ
sns.set_theme(style="whitegrid")
SYN = " (SYNTHETIC test data)"

def _s(fig, n): fig.tight_layout(); fig.savefig(VIZ / n, dpi=150); plt.close(fig)

def charts(df, city, comp, tourism, fin):
    VIZ.mkdir(exist_ok=True)
    f, ax = plt.subplots(1, 2, figsize=(11, 4))
    city.set_index("city")["businesses_SYNTHETIC"].plot.bar(ax=ax[0], title="Businesses per city" + SYN)
    city.set_index("city")["median_price_SYNTHETIC"].plot.bar(ax=ax[1], title="Median price PKR" + SYN); _s(f, "city_comparison.png")
    f, ax = plt.subplots(figsize=(8, 4)); sns.boxplot(data=df[df.is_lodging == 1], x="category", y="price_pkr", ax=ax); ax.set_yscale("log")
    ax.set_title("Room price by lodging type" + SYN); _s(f, "hotel_price_analysis.png")
    f, ax = plt.subplots(figsize=(9, 5)); sns.heatmap(comp.pivot(index="city", columns="category", values="competitors"), annot=True, fmt=".0f", cmap="Blues", ax=ax)
    ax.set_title("Competitor counts" + SYN); _s(f, "competition_analysis.png")
    t = tourism[tourism.metric.str.startswith("inbound_arrivals_from")].copy(); t["country"] = t.metric.str.replace("inbound_arrivals_from_", "")
    f, ax = plt.subplots(figsize=(9, 4)); sns.barplot(data=t, x="country", y="value", hue="year", ax=ax); ax.tick_params(axis="x", rotation=45)
    ax.set_title("Inbound arrivals by source market (real, reported)"); _s(f, "tourism_trends.png")
    b = fin[fin.scenario == "base"]
    f, ax = plt.subplots(1, 2, figsize=(10, 4)); ax[0].bar(b.business, b.capital_pkr / 1e6); ax[0].set_title("Capital (PKR m) - assumption")
    ax[1].bar(b.business, b.operating_profit / 1e6); ax[1].set_title("Base operating profit (PKR m) - assumption"); _s(f, "investment_comparison.png")
    f, ax = plt.subplots(figsize=(8, 4)); sns.barplot(data=fin, x="business", y=fin.operating_profit / 1e6, hue="scenario", ax=ax)
    ax.set_ylabel("PKR m"); ax.set_title("Operating profit by scenario (assumption-based)"); _s(f, "profitability_analysis.png")

def text_pdf(path, title, paras):
    lines = []
    for p in paras:
        for block in str(p).split("\n"):
            block = block.rstrip().replace("$", "USD ")
            if not block:
                lines.append("")
            else:
                lines.extend(textwrap.wrap(block, 95) or [""])
        lines.append("")
    with PdfPages(path) as pdf:
        for i in range(0, max(len(lines),1), 48):
            f = plt.figure(figsize=(8.27, 11.69))
            f.text(.06, .96, title if i == 0 else title + " (cont.)", size=14, weight="bold")
            f.text(.06, .93, "\n".join(lines[i:i + 48]), va="top", size=8.5, family="monospace", usetex=False)
            f.text(.06, .02, "Synthetic/test business data. Scenarios/baselines only - not real-market predictions.", size=7, style="italic")
            pdf.savefig(f); plt.close(f)
