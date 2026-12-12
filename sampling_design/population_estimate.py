from math import fsum
from .observed_units import observed_units
from .inverse_inclusion import poisson_contributions


def population_total(rows):
    """Horvitz–Thompson total and variance estimate under independent inclusion."""
    contributions = tuple(poisson_contributions(observed_units(rows)))
    return tuple(fsum(row[k] for row in contributions) for k in (0, 1))
