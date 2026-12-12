import sampling_design as api
import unittest


class BaselineExamples(unittest.TestCase):
    def test_neyman(self):
        self.assertEqual(
            api.neyman({"easy": (2, 0), "hard": (4, 3)}, 3),
            ({"easy": 1, "hard": 2}, 1.0),
        )

    def test_systematic_pps(self):
        self.assertEqual(
            api.systematic_pps({"a": ".25", "b": ".75", "c": "1"}, 2, ".25"),
            (("b", 0.75), ("c", 1)),
        )

    def test_population_total(self):
        self.assertEqual(api.population_total([("a", 2, 0.5), ("b", 3, 1)]), (7.0, 8.0))

    def test_control_variate(self):
        self.assertEqual(
            api.control_variate([(2, 1), (4, 2)], [(6, 3), (8, 4)], 2), (4.0, 2.0, 0.0)
        )

    def test_importance(self):
        self.assertEqual(
            api.importance([(2, -10000), (4, -10000)]),
            {"effective_n": 2.0, "largest_share": 0.5, "mean": 3.0},
        )

    def test_halton(self):
        self.assertEqual(
            api.halton((2, 3), 0, 3),
            ((0.0, 0.0), (0.5, 0.3333333333333333), (0.25, 0.6666666666666666)),
        )

    def test_latin_grid(self):
        self.assertEqual(api.latin_grid(1, 2, 7), ((0.5, 0.5),))

    def test_antithetic(self):
        self.assertEqual(
            api.antithetic([(0.25,), (0.75,)], lambda point: point[0]), (0.5, 0.0, 2)
        )

    def test_rejection(self):
        self.assertEqual(
            api.rejection([("a", 0), ("b", 1), ("c", 2)], [0.0, 0.25, 0.9], 2, 3),
            (("b", "c"), 3),
        )

    def test_block_means(self):
        self.assertEqual(
            api.block_means([0, 2, 2, 4, 100], 2),
            {"blocks": 2, "mean": 2.0, "remainder": 1, "standard_error": 1.0},
        )
