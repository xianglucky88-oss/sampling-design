from math import fsum
from .stratum_capacity import available_strata
from .variance_gains import allocate


def neyman(strata, budget):
    strata = available_strata(strata)
    population = sum(size for size, _ in strata.values())
    if not strata or type(budget) is not int or not len(strata) <= budget <= population:
        raise ValueError("budget cannot cover all strata")
    counts = allocate(strata, budget)
    variance = fsum(
        (size / population * spread) ** 2 * (1 / counts[key] - 1 / size)
        for key, (size, spread) in strata.items()
    )
    return counts, variance
