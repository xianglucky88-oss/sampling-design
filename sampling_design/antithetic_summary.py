from math import fsum, sqrt
from .uniform_complements import reflected
from .paired_reductions import pair_means


def antithetic(points, evaluate):
    mids = tuple(pair_means(reflected(points), evaluate))
    if not mids:
        raise ValueError("requires at least one pair")
    mean = fsum(mids) / len(mids)
    squared_error = fsum((y - mean) ** 2 for y in mids)
    error = (
        sqrt(squared_error / (len(mids) * (len(mids) - 1))) if len(mids) > 1 else None
    )
    return mean, error, len(mids)
