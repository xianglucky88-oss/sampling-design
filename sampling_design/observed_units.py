from math import isfinite


def observed_units(rows):
    seen = set()
    for key, value, probability in rows:
        if key in seen or not isfinite(value) or not 0 < probability <= 1:
            raise ValueError("invalid observed sampling unit")
        seen.add(key)
        yield key, value, probability
