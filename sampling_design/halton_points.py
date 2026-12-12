from .halton_parameters import verified_bases
from .digit_reversal import radical_inverse


def halton(bases, start, count, stride=1):
    if (
        any(type(n) is not int for n in (start, count, stride))
        or min(start, count) < 0
        or stride < 1
    ):
        raise ValueError("invalid sequence window")
    bases = verified_bases(bases)
    return tuple(
        tuple(radical_inverse(index, base) for base in bases)
        for index in range(start, start + count * stride, stride)
    )
