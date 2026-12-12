from math import isfinite, inf


def log_rows(rows):
    rows = tuple(rows)
    if not rows or any(
        not isfinite(y) or (not isfinite(w) and w != -inf) for y, w in rows
    ):
        raise ValueError("expected finite observations and finite or zero log weights")
    if all(w == -inf for _, w in rows):
        raise ValueError("all weights are zero")
    return rows
