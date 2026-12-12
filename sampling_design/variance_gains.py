from heapq import heappop, heappush


def marginal_gain(size, spread, allocated):
    return (size * spread) ** 2 / (allocated * (allocated + 1))


def allocate(strata, budget):
    entries = tuple(strata)
    counts = dict.fromkeys(entries, 1)
    heap = []
    for index, key in enumerate(entries):
        size, spread = strata[key]
        if size > 1:
            heappush(heap, (-marginal_gain(size, spread, 1), index))
    for _ in range(budget - len(entries)):
        _, index = heappop(heap)
        key = entries[index]
        size, spread = strata[key]
        counts[key] += 1
        if counts[key] < size:
            heappush(heap, (-marginal_gain(size, spread, counts[key]), index))
    return counts
