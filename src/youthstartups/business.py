"""The basic sums of a small business."""

from math import ceil, log


def customers_needed(monthly_revenue, price):
    """Paying customers needed for a monthly revenue."""
    if price <= 0:
        raise ValueError("price must be positive")
    return ceil(monthly_revenue / price - 1e-9)


def lifetime_value(price, gross_margin, monthly_churn):
    """Expected gross profit from one customer who leaves with a fixed chance each month."""
    if not 0 < monthly_churn <= 1:
        raise ValueError("monthly_churn must be in (0, 1]")
    return price * gross_margin / monthly_churn


def payback_months(acquisition_cost, price, gross_margin):
    """Months until a customer has paid back the cost of winning them."""
    return acquisition_cost / (price * gross_margin)


def visitors_needed(rate, certainty=0.95):
    """Visitors needed to see at least one sale with this certainty, if a share `rate` buys."""
    if not 0 < rate < 1 or not 0 < certainty < 1:
        raise ValueError("rate and certainty must be between 0 and 1")
    return ceil(log(1 - certainty) / log(1 - rate) - 1e-9)
