from math import isfinite


def paired_rows(observations, minimum):
    rows = tuple(observations)
    if len(rows) < minimum or any(not isfinite(y) or not isfinite(x) for y, x in rows):
        raise ValueError("invalid paired sample")
    return rows
