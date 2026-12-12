from math import fsum


def pilot_slope(rows):
    mu_y = fsum(y for y, _ in rows) / len(rows)
    mu_x = fsum(x for _, x in rows) / len(rows)
    noise = fsum((x - mu_x) ** 2 for _, x in rows)
    return fsum((x - mu_x) * (y - mu_y) for y, x in rows) / noise if noise else 0.0
