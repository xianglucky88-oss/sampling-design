from math import exp, fsum


def normalized_weights(log_weights):
    maximum = max(log_weights)
    relative = [exp(w - maximum) for w in log_weights]
    total = fsum(relative)
    return tuple(w / total for w in relative)
