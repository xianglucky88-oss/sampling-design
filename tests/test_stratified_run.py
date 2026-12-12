import itertools
import unittest
from dataclasses import replace
from fractions import Fraction
from statistics import variance

from sampling_design import StratifiedDesign, StratifiedRun, run_stratified
from sampling_design.adaptive_quota import followup_quotas


class StratifiedRunTests(unittest.TestCase):
    def test_full_census_enumerates_units_once_and_has_zero_variance(self):
        population = {"a": [2, 4, -4, 5, 10], "b": [4], "c": [0, 4, 1]}
        design = StratifiedDesign(
            tuple((k, len(v)) for k, v in population.items()), 9, 2, 23
        )
        visited = []

        def observe(key, unit):
            visited.append((key, unit))
            return population[key][unit]

        result = run_stratified(design, observe)
        self.assertEqual(len(visited), len(set(visited)))
        self.assertEqual(len(visited), design.budget)
        self.assertAlmostEqual(result.total, sum(map(sum, population.values())))
        self.assertEqual(result.variance, 0)
        self.assertEqual(result.strata["b"].followup_count, 0)

    def test_journal_resume_before_and_after_pilot_boundary(self):
        design = StratifiedDesign((("b", 12), ("a", 13)), 12, 2, 47)
        full = StratifiedRun(design)
        while (request := full.next_request()) is not None:
            full.observe(request, request.unit ** (1 if request.stratum == "a" else 2))
        for split in range(design.budget + 1):
            resumed = StratifiedRun.restore(design, full.journal[:split])
            for item in full.journal[split:]:
                self.assertEqual(resumed.next_request(), item.request)
                resumed.observe(item.request, item.value)
            self.assertEqual(full.estimate(), resumed.estimate())

    def test_conditional_estimate_uses_pilot_total_and_followup_fpc(self):
        population = [3, 9, 17, -5, 2, 4, 61, 19, 11]
        run = StratifiedRun(StratifiedDesign((("one", len(population)),), 5, 2, 3))
        while (item := run.next_request()) is not None:
            run.observe(item, population[item.unit])
        sample = [
            item.value for item in run.journal if item.request.stage == "followup"
        ]
        pilot = [item.value for item in run.journal if item.request.stage == "pilot"]
        remaining = len(population) - len(pilot)
        result = run.estimate()
        self.assertAlmostEqual(
            result.total, sum(pilot) + remaining * sum(sample) / len(sample)
        )
        self.assertAlmostEqual(
            result.variance,
            remaining * (remaining - len(sample)) * variance(sample) / len(sample),
        )

    def test_allocation_matches_exact_integer_optimum(self):
        capacities = {"a": 5, "b": 7, "c": 4, "tiny": 1}
        spreads = {"a": 3.25, "b": 0.5, "c": 7.5, "tiny": 0}
        for budget in range(7, 18):
            observed = followup_quotas(capacities, spreads, budget)

            def loss(quotas):
                return sum(
                    Fraction(spreads[k]) * capacities[k] ** 2 / q
                    for k, q in zip(capacities, quotas)
                )

            candidates = itertools.product(
                *(range(min(2, size), size + 1) for size in capacities.values())
            )
            expected = min(
                loss(candidate) for candidate in candidates if sum(candidate) == budget
            )
            self.assertEqual(loss(observed.values()), expected)

    def test_invalid_observation_does_not_advance_and_tamper_is_detected(self):
        design = StratifiedDesign((("s", 10),), 4, 2, 1)
        run = StratifiedRun(design)
        request = run.next_request()
        with self.assertRaisesRegex(ValueError, "finish"):
            run.estimate()
        with self.assertRaisesRegex(ValueError, "outstanding"):
            run.observe(replace(request, sequence=9), 2)
        with self.assertRaisesRegex(ValueError, "finite"):
            run.observe(request, float("nan"))
        self.assertEqual(run.next_request(), request)
        self.assertFalse(run.journal)
        run.observe(request, 3)
        with self.assertRaisesRegex(ValueError, "journal"):
            StratifiedRun.restore(
                design, [replace(run.journal[0], request=replace(request, sequence=4))]
            )

    def test_huge_population_draws_are_lazy(self):
        design = StratifiedDesign((("big", 10**14),), 4, 2, 99)
        run = StratifiedRun(design)
        for _ in range(4):
            request = run.next_request()
            self.assertLess(request.unit, 10**14)
            run.observe(request, 1)
        self.assertEqual(len({item.request.unit for item in run.journal}), 4)
        self.assertEqual(run.estimate().total, 10**14)
