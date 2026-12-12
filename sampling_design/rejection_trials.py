from itertools import islice


def accepted_trials(weighted, uniforms, limit):
    uniforms = iter(uniforms)
    for value, threshold in islice(weighted, limit):
        try:
            draw = next(uniforms)
        except StopIteration as exc:
            raise ValueError("insufficient uniforms") from exc
        if not 0 <= draw < 1:
            raise ValueError("uniform must be in [0,1)")
        yield draw < threshold, value
