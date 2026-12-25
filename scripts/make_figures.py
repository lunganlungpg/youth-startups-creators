"""Draw all figures: python scripts/make_figures.py. Output: figures/*.svg, *.png."""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

import youthstartups as ys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
BLUE, ORANGE = "#257de0", "#e0601f"
INK, MUTED, GREY = "#191919", "#666666", "#a3a3a3"
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.7,
    "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2,
    "svg.hashsalt": "youth", "figure.constrained_layout.use": True, "savefig.facecolor": "white"})
C = ys.load_claims()


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print(name)


def creator_income():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.5), width_ratios=(1.5, 1))
    year = ys.SkewedIncome.from_shares(1e4, 0.487, 1e5, 0.943)
    xs = [10 ** (2.5 + i / 50) for i in range(161)]
    a.plot(xs, [100 * year.share_below(x) for x in xs], color=BLUE)
    a.plot([1e4, 1e5], [48.7, 94.3], "o", color=INK, ms=6, mec="white", mew=1)
    a.text(1.25e4, 44, "48.7% below 10,000", fontsize=8.5)
    a.text(1.05e5, 87.5, "94.3% below\n100,000", fontsize=8.5, va="top")
    at = 100 * year.share_below(3000)
    a.plot([3000, 3000], [0, at], color=ORANGE, lw=1.5, ls=(0, (4, 2)))
    a.text(3600, 3, "3,000 is the median payment\nper campaign, not per year", fontsize=8,
           va="bottom")
    a.set(xscale="log", title="(a) Yearly income of US creators", xlabel="Income (US$ a year)",
          ylabel="Creators who earn less (%)", ylim=(0, 102), xlim=(xs[0], xs[-1]))
    a.xaxis.set_major_formatter(mpl.ticker.StrMethodFormatter("{x:,.0f}"))
    pay = ys.SkewedIncome.from_median_mean(3000, 11400)
    for i, (q, seen) in enumerate(((0.1, 62), (0.01, 21))):
        for dx, h, color, name in ((-0.18, seen, GREY, "reported"),
                                   (0.18, 100 * pay.top_share(q), BLUE, "lognormal model")):
            b.bar(i + dx, h, 0.33, color=color, label=name if i == 0 else None)
            b.text(i + dx, h + 1.5, f"{h:.0f}%", ha="center", fontsize=8.5)
    b.set(title="(b) Brand payments", ylabel="Share of all payments (%)",
          ylim=(0, 82), xticks=(0, 1), xticklabels=("top 10%", "top 1%"))
    b.grid(axis="x", visible=False)
    b.legend(loc="upper right")
    save(fig, "creator_income")


def customers():
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    prices = [10 + 0.5 * i for i in range(481)]
    goal = C["saas_mrr"]["value"]
    ax.plot(prices, [goal / p for p in prices], color=BLUE)
    for p in (29, 199):
        n = ys.customers_needed(goal, p)
        ax.plot(p, goal / p, "o", color=INK, ms=6, mec="white", mew=1)
        ax.annotate(f"US\\${p}: {n} customers", (p, goal / p), (8, 8), textcoords="offset points",
                    fontsize=8.5)
    ax.set(xlim=(0, 260), ylim=(0, 430), xlabel="Price (US\\$ a month)", ylabel="Paying customers")
    save(fig, "customers")


if __name__ == "__main__":
    creator_income()
    customers()
