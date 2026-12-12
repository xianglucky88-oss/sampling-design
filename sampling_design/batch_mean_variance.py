from math import fsum, sqrt


def independent_error(means):
    count = len(means)
    if count < 2:
        return None
    center = fsum(means) / count
    return sqrt(fsum((y - center) ** 2 for y in means) / (count * (count - 1)))
