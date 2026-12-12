from math import fsum
from .stationary_blocks import blocks
from .batch_mean_variance import independent_error


def block_means(rows, width):
    means = []
    remainder = 0
    for block in blocks(rows, width):
        if len(block) == width:
            means.append(fsum(block) / width)
        else:
            remainder = len(block)
    return {
        "mean": fsum(means) / len(means) if means else None,
        "standard_error": independent_error(means),
        "blocks": len(means),
        "remainder": remainder,
    }
