from .inclusion_sizes import as_probability, inclusion_sizes
from .sample_thresholds import crossings


def systematic_pps(probabilities, count, origin):
    origin = as_probability(origin)
    if not 0 <= origin < 1:
        raise ValueError("uniform origin must be in [0,1)")
    probabilities = inclusion_sizes(probabilities, count)
    return tuple((key, probabilities[key]) for key in crossings(probabilities, origin))
