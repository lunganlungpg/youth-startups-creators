"""Recompute results/ (consistency checks, reference values for R and Kotlin) and the page data.

    python scripts/make_results.py
"""

import csv
import json
import re
from pathlib import Path

import youthstartups as ys

ROOT = Path(__file__).resolve().parents[1]
C = ys.load_claims()


def v(key):
    return ys.value(C, key)


def checks():
    """Rows: check, worked out, reported, unit, reading."""
    pay = ys.SkewedIncome.from_median_mean(v("campaign_median"), v("campaign_mean"))
    year = ys.SkewedIncome.from_shares(1e4, v("creator_under10") / 100, 1e5,
                                       1 - v("creator_over100") / 100)
    goal = v("saas_mrr")
    return [
        ("Median creator income a year, from the income bands", f"{year.median:,.0f}", "3,000",
         "US$", "does not agree: the 3,000 is per campaign"),
        ("The three income bands together",
         f"{v('creator_under10') + v('creator_mid') + v('creator_over100'):.0f}", "100", "%",
         "agrees"),
        ("Payments to the top 10%, from median and average", f"{100 * pay.top_share(0.1):.0f}",
         f"{v('campaign_top10'):.0f}", "%", "agrees closely"),
        ("Payments to the top 1%, from median and average", f"{100 * pay.top_share(0.01):.0f}",
         f"{v('campaign_top1'):.0f}", "%", "agrees roughly"),
        ("Customers for the median small software firm, at US$29 and US$199 a month",
         f"{ys.customers_needed(goal, 29)} and {ys.customers_needed(goal, 199)}", "", "customers",
         "derived"),
        ("Funding of Indian consumer e-commerce the year before", f"{v('b2c_funding') / 0.67:.1f}",
         "", "US$ billion", "derived from a fall of 33%"),
    ]


def reference():
    """Rows: function, arguments separated by spaces, value."""
    rows = []

    def add(name, args, result):
        rows.append((name, " ".join(repr(float(x)) for x in args), repr(float(result))))

    add("top_share", (3000, 11400, 0.1),
        ys.SkewedIncome.from_median_mean(3000, 11400).top_share(0.1))
    add("top_share", (3000, 11400, 0.01),
        ys.SkewedIncome.from_median_mean(3000, 11400).top_share(0.01))
    add("median_from_shares", (10000.0, 0.487, 100000.0, 0.943),
        ys.SkewedIncome.from_shares(10000.0, 0.487, 100000.0, 0.943).median)
    add("customers_needed", (4200, 29), ys.customers_needed(4200, 29))
    add("customers_needed", (4200, 199), ys.customers_needed(4200, 199))
    add("customers_needed", (400, 100), ys.customers_needed(400, 100))
    add("lifetime_value", (100, 0.8, 0.05), ys.lifetime_value(100, 0.8, 0.05))
    add("payback_months", (240, 100, 0.8), ys.payback_months(240, 100, 0.8))
    add("visitors_needed", (0.02, 0.95), ys.visitors_needed(0.02, 0.95))
    add("visitors_needed", (0.01, 0.99), ys.visitors_needed(0.01, 0.99))
    return rows


def write(name, header, rows):
    path = ROOT / "results" / name
    with open(path, "w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    print(f"{path.relative_to(ROOT)}: {len(rows)} rows")


def embed():
    """Put the claims into docs/index.html, which must work as a single file."""
    keep = ("id", "topic", "region", "group", "metric", "value", "low", "high", "unit", "period",
            "n", "source", "check", "check_url", "note")
    data = [{k: r[k] for k in keep if r[k] not in ("", None)} for r in C.values()]
    text = ",\n".join(json.dumps(d, ensure_ascii=False) for d in data).replace("</", "<\\/")
    path = ROOT / "docs" / "index.html"
    page = path.read_text(encoding="utf-8")
    page, found = re.subn(r"/\*claims\*/.*?/\*end\*/", lambda _: f"/*claims*/[{text}]/*end*/", page,
                          count=1, flags=re.S)
    if not found:
        raise SystemExit("docs/index.html has no place for the claims")
    path.write_text(page, encoding="utf-8")
    print(f"docs/index.html: {len(data)} claims")


if __name__ == "__main__":
    write("checks.csv", ("check", "worked_out", "reported", "unit", "reading"), checks())
    write("reference.csv", ("function", "arguments", "value"), reference())
    embed()
