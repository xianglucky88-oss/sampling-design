from .envelope_weights import bounded_weights
from .rejection_trials import accepted_trials


def rejection(proposals, uniforms, bound, limit):
    if type(limit) is not int or limit < 0:
        raise ValueError("invalid proposal limit")
    accepted = []
    tried = 0
    for keep, value in accepted_trials(
        bounded_weights(proposals, bound), uniforms, limit
    ):
        tried += 1
        if keep:
            accepted.append(value)
    return tuple(accepted), tried
