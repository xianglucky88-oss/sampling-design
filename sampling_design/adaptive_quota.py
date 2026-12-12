"""Bounded allocation of the follow-up sample from pilot variation."""

from fractions import Fraction
from heapq import heapify, heappop, heappush


def followup_quotas(remaining, variance, budget):
    quotas = {key: min(size, 2) for key, size in remaining.items()}
    # Work with variance directly. Exact comparisons avoid overflow from size**2
    # and preserve deterministic ordering when stratum gains tie.
    weights = {
        key: Fraction(variance[key]) * size * size for key, size in remaining.items()
    }

    def entry(key):
        count = quotas[key]
        return -weights[key] / (count * (count + 1)), -remaining[key] + count, key

    heap = [entry(key) for key, count in quotas.items() if count < remaining[key]]
    heapify(heap)
    for _ in range(budget - sum(quotas.values())):
        _, _, key = heappop(heap)
        quotas[key] += 1
        if quotas[key] < remaining[key]:
            heappush(heap, entry(key))
    return quotas
