import itertools
import unittest
from fractions import Fraction
from sampling_design import (
    halton,
    importance,
    latin_grid,
    neyman,
    rejection,
    systematic_pps,
)


class SamplingBoundaries(unittest.TestCase):
    def test_integer_allocation_matches_exhaustive_search(self):
        strata = {"a": (3, 2), "b": (4, 0.5), "c": (3, 3)}
        feasible = itertools.product(
            *(range(1, size + 1) for size, _ in strata.values())
        )

        def variance(counts):
            return sum(
                (size / 10 * spread) ** 2 * (1 / n - 1 / size)
                for n, (size, spread) in zip(counts, strata.values())
            )

        counts, expected = neyman(strata, 7)
        self.assertEqual(sum(counts.values()), 7)
        self.assertAlmostEqual(
            expected, min(variance(n) for n in feasible if sum(n) == 7)
        )

    def test_pps_boundary_never_draws_zero_probability_item(self):
        probabilities = {"x": 0, "y": 0.1, "z": 0.9, "w": 1}
        self.assertEqual(
            systematic_pps(probabilities, 2, 0.1), (("z", Fraction(9, 10)), ("w", 1))
        )

    def test_interleaved_workers_match_the_complete_sequence(self):
        combined = halton((2, 3, 5), 0, 10)
        self.assertEqual(combined[::2], halton((2, 3, 5), 0, 5, stride=2))
        self.assertEqual(combined[1::2], halton((2, 3, 5), 1, 5, stride=2))

    def test_latin_grid_occupies_each_stratum_exactly_once(self):
        points = latin_grid(11, 3, 123, centered=False)
        self.assertEqual(points, latin_grid(11, 3, 123, centered=False))
        for coordinate in zip(*points):
            self.assertEqual(sorted(int(x * 11) for x in coordinate), list(range(11)))

    def test_importance_is_invariant_under_log_shift(self):
        base = [(1, -2), (2, 0), (11, float("-inf"))]
        self.assertEqual(importance(base), importance([(v, w - 5000) for v, w in base]))

    def test_rejection_budget_does_not_consume_next_candidate(self):
        proposals = iter([("x", 1), ("y", 20)])
        self.assertEqual(rejection(proposals, [0], 1, limit=1), (("x",), 1))
        self.assertEqual(next(proposals), ("y", 20))
