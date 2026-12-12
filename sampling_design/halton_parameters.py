from math import gcd
from itertools import combinations


def verified_bases(bases):
    bases = tuple(bases)
    if not bases or any(type(base) is not int or base < 2 for base in bases):
        raise ValueError("need integer bases of at least two")
    if any(gcd(a, b) != 1 for a, b in combinations(bases, 2)):
        raise ValueError("bases must be pairwise coprime")
    return bases
