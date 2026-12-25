"""Skewed incomes described by a lognormal distribution."""

from dataclasses import dataclass
from math import exp, log, sqrt
from statistics import NormalDist

N = NormalDist()


@dataclass(frozen=True)
class SkewedIncome:
    """Income X with log X normal: mean mu, standard deviation sigma."""

    mu: float
    sigma: float

    @classmethod
    def from_shares(cls, x1, below1, x2, below2):
        """Fit to two known points: a share below1 earns less than x1, below2 less than x2."""
        if not (0 < x1 < x2 and 0 < below1 < below2 < 1):
            raise ValueError("need 0 < x1 < x2 and 0 < below1 < below2 < 1")
        z1, z2 = N.inv_cdf(below1), N.inv_cdf(below2)
        sigma = (log(x2) - log(x1)) / (z2 - z1)
        return cls(log(x1) - sigma * z1, sigma)

    @classmethod
    def from_median_mean(cls, median, mean):
        """Fit to a median and a mean. The mean must be the larger one."""
        if not 0 < median < mean:
            raise ValueError("need 0 < median < mean")
        return cls(log(median), sqrt(2 * log(mean / median)))

    @property
    def median(self):
        return exp(self.mu)

    @property
    def mean(self):
        return exp(self.mu + self.sigma**2 / 2)

    def share_below(self, x):
        """Share of people who earn less than x."""
        return N.cdf((log(x) - self.mu) / self.sigma)

    def top_share(self, q):
        """Share of all income that goes to the top fraction q of people."""
        if not 0 < q < 1:
            raise ValueError("q must be between 0 and 1")
        return N.cdf(self.sigma - N.inv_cdf(1 - q))
