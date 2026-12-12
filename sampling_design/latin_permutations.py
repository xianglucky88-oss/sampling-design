from random import Random


def permutations(n, dimensions, seed):
    rng = Random(seed)
    result = []
    for _ in range(dimensions):
        indices = list(range(n))
        rng.shuffle(indices)
        result.append(indices)
    return tuple(zip(*result))
