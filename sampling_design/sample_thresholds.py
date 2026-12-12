def crossings(probabilities, origin):
    upper = 0
    next_point = origin
    for key, p in probabilities.items():
        upper += p
        if next_point < upper:
            yield key
            next_point += 1
