"""Read the table of claims in data/claims.csv."""

import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "claims.csv"
NUMBERS = ("value", "low", "high", "n")


def load_claims(path=DATA):
    """All claims as a dictionary from id to row. Empty numbers become None."""
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        for key in NUMBERS:
            row[key] = float(row[key]) if row[key] else None
    return {row["id"]: row for row in rows}


def value(claims, key):
    """The number of one claim."""
    return claims[key]["value"]
