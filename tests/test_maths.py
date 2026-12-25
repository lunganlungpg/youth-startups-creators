"""Mathematical properties of every function, and the values shared with R and Kotlin."""

import csv
import random
from pathlib import Path

import pytest

import youthstartups as ys

ROOT = Path(__file__).resolve().parents[1]


def test_income_goes_through_the_points_it_was_fitted_to():
    fit = ys.SkewedIncome.from_shares(1e4, 0.487, 1e5, 0.943)
    assert fit.share_below(1e4) == pytest.approx(0.487)
    assert fit.share_below(1e5) == pytest.approx(0.943)
    pay = ys.SkewedIncome.from_median_mean(3000, 11400)
    assert (pay.median, pay.mean) == (pytest.approx(3000), pytest.approx(11400))


def test_top_share_against_simulation():
    pay = ys.SkewedIncome(0.0, 0.8)
    rng = random.Random(7)
    x = sorted((rng.lognormvariate(0, 0.8) for _ in range(200_000)), reverse=True)
    assert pay.top_share(0.1) == pytest.approx(sum(x[:20_000]) / sum(x), abs=0.005)
    assert 0.1 < pay.top_share(0.1) < pay.top_share(0.5) < 1


def test_business_sums():
    assert ys.customers_needed(4200, 199) == 22
    assert ys.customers_needed(400, 100) == 4
    assert ys.lifetime_value(100, 0.8, 0.05) == pytest.approx(1600)
    assert ys.payback_months(240, 100, 0.8) == pytest.approx(3)


def test_lifetime_value_matches_the_sum_over_months():
    alive, total = 1.0, 0.0
    for _ in range(2000):
        total += alive * 100 * 0.8
        alive *= 0.95
    assert ys.lifetime_value(100, 0.8, 0.05) == pytest.approx(total)


def test_visitors_needed_is_the_smallest_number_that_works():
    n = ys.visitors_needed(0.02)
    assert 1 - 0.98**n >= 0.95 > 1 - 0.98 ** (n - 1)


@pytest.mark.parametrize("call", [
    lambda: ys.SkewedIncome.from_shares(10, 0.9, 20, 0.5),
    lambda: ys.SkewedIncome.from_median_mean(10, 9),
    lambda: ys.lifetime_value(1, 1, 0),
    lambda: ys.customers_needed(1, 0),
    lambda: ys.visitors_needed(0),
])
def test_impossible_input_is_refused(call):
    with pytest.raises(ValueError):
        call()


def test_reference_values():
    functions = {
        "top_share": lambda a, b, c: ys.SkewedIncome.from_median_mean(a, b).top_share(c),
        "median_from_shares": lambda a, b, c, d: ys.SkewedIncome.from_shares(a, b, c, d).median,
        "customers_needed": lambda a, b: ys.customers_needed(a, b),
        "lifetime_value": lambda a, b, c: ys.lifetime_value(a, b, c),
        "payback_months": lambda a, b, c: ys.payback_months(a, b, c),
        "visitors_needed": lambda a, b: ys.visitors_needed(a, b),
    }
    with open(ROOT / "results" / "reference.csv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {r["function"] for r in rows} == set(functions)
    for r in rows:
        got = functions[r["function"]](*map(float, r["arguments"].split()))
        assert got == pytest.approx(float(r["value"]), rel=1e-9, abs=1e-9)
