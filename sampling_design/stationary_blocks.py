from itertools import islice
from math import isfinite


def blocks(rows, width):
    if type(width) is not int or width < 1:
        raise ValueError("invalid batch width")
    rows = iter(rows)
    while block := tuple(islice(rows, width)):
        if not all(map(isfinite, block)):
            raise ValueError("nonfinite simulation output")
        yield block
