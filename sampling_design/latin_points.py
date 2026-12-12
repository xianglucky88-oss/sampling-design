from random import Random
from .latin_permutations import permutations
from .cell_coordinates import coordinates


def latin_grid(n, dimensions, seed, centered=True):
    if (
        any(type(x) is not int or x < 1 for x in (n, dimensions))
        or type(seed) is not int
    ):
        raise ValueError("invalid grid or seed")
    cells = permutations(n, dimensions, seed)
    rng = Random(seed ^ 0x9E3779B97F4A7C15)
    jitters = (0.5 if centered else rng.random() for _ in range(n * dimensions))
    return tuple(coordinates(cells, n, jitters))
