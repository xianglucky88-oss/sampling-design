from math import fsum, isfinite
from .pilot_groups import paired_rows
from .pilot_slope import pilot_slope


def control_variate(pilot, estimation, known_mean):
    if not isfinite(known_mean):
        raise ValueError("known mean must be finite")
    beta = pilot_slope(paired_rows(pilot, 2))
    rows = paired_rows(estimation, 1)
    reduced = [y - beta * (x - known_mean) for y, x in rows]
    mean = fsum(reduced) / len(reduced)
    sample_variance = (
        fsum((y - mean) ** 2 for y in reduced) / (len(reduced) - 1)
        if len(reduced) > 1
        else None
    )
    return mean, beta, sample_variance
