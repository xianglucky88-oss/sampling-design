from math import isfinite


def pair_means(points, evaluate):
    for a, b in points:
        x, y = evaluate(a), evaluate(b)
        if not isfinite(x) or not isfinite(y):
            raise ValueError("nonfinite simulation output")
        yield x / 2 + y / 2
