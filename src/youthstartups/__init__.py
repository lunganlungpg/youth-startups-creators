"""Youth startups and creators: checks and simple mathematics for published figures."""

from .business import customers_needed, lifetime_value, payback_months, visitors_needed
from .claims import load_claims, value
from .income import SkewedIncome

__all__ = [
    "SkewedIncome", "customers_needed", "lifetime_value", "load_claims", "payback_months",
    "value", "visitors_needed",
]
__version__ = "0.1.0"
