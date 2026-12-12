from math import isfinite


def bounded_weights(proposals, bound):
    if not isfinite(bound) or bound <= 0:
        raise ValueError("envelope must be positive and finite")
    for value, ratio in proposals:
        if not isfinite(ratio) or not 0 <= ratio <= bound:
            raise ValueError("proposal violates envelope")
        yield value, ratio / bound
