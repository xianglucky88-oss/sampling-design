from fractions import Fraction


def as_probability(value):
    """Treat decimal inputs as written, keeping exact rational endpoints."""
    return Fraction(str(value)) if isinstance(value, float) else Fraction(value)


def inclusion_sizes(probabilities, count):
    if type(count) is not int or count < 0:
        raise ValueError("sample count must be nonnegative")
    exact = {item: as_probability(p) for item, p in probabilities.items()}
    if any(not 0 <= p <= 1 for p in exact.values()) or sum(exact.values()) != count:
        raise ValueError("inclusion probabilities must be in [0,1] and sum to count")
    return exact
