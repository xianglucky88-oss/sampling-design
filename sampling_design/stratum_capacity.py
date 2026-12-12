from math import isfinite


def available_strata(strata):
    normalized = dict(strata)
    for size, spread in normalized.values():
        if type(size) is not int or size < 1 or not isfinite(spread) or spread < 0:
            raise ValueError("invalid stratum size or spread")
    return normalized
