"""Conditional estimates over the unsampled remainder of each stratum."""

from dataclasses import dataclass
from math import fsum, isfinite, sqrt


@dataclass(frozen=True, slots=True)
class StratumEstimate:
    size: int
    pilot_count: int
    followup_count: int
    total: float
    variance: float


@dataclass(frozen=True, slots=True)
class StratifiedEstimate:
    total: float
    mean: float
    variance: float
    standard_error: float
    strata: dict[str, StratumEstimate]


def stratum_estimate(size, pilot, sample):
    remaining = size - pilot.count
    total = fsum((pilot.mean * pilot.count, sample.mean * remaining))
    variance = 0.0
    if 0 < sample.count < remaining:
        variance = (
            remaining * (remaining - sample.count) / sample.count * sample.variance
        )
    if not isfinite(total) or not isfinite(variance):
        raise OverflowError("stratified estimate overflowed")
    return StratumEstimate(size, pilot.count, sample.count, total, variance)


def combine_estimates(strata):
    total = fsum(item.total for item in strata.values())
    variance = fsum(item.variance for item in strata.values())
    return StratifiedEstimate(
        total,
        total / sum(item.size for item in strata.values()),
        variance,
        sqrt(variance),
        strata,
    )
