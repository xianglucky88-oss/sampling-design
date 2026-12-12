"""Streaming sample means and unbiased variances."""

from dataclasses import dataclass
from math import isfinite


@dataclass(slots=True)
class Moments:
    count: int = 0
    mean: float = 0.0
    m2: float = 0.0

    def add(self, value):
        if not isfinite(value):
            raise ValueError("observation must be finite")
        count = self.count + 1
        delta = value - self.mean
        mean = self.mean + delta / count
        m2 = self.m2 + delta * (value - mean)
        if not isfinite(mean) or not isfinite(m2):
            raise OverflowError("observation moments overflowed")
        self.count, self.mean, self.m2 = count, mean, m2

    @property
    def variance(self):
        return max(0.0, self.m2 / (self.count - 1)) if self.count > 1 else 0.0
