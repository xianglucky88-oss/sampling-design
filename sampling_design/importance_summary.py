from math import fsum
from .weighted_observations import log_rows
from .weight_normalization import normalized_weights


def importance(rows):
    rows = log_rows(rows)
    weights = normalized_weights(tuple(w for _, w in rows))
    return {
        "mean": fsum(y * m for (y, _), m in zip(rows, weights)),
        "effective_n": 1 / fsum(w * w for w in weights),
        "largest_share": max(weights),
    }
