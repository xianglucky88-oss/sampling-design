"""Validate and freeze the inputs to a two-stage finite-population design."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class StratifiedDesign:
    strata: tuple[tuple[str, int], ...]
    budget: int
    pilot_per_stratum: int
    seed: int

    def __post_init__(self):
        strata = tuple((name, size) for name, size in self.strata)
        if not strata or any(
            not isinstance(name, str) or not name or type(size) is not int or size < 1
            for name, size in strata
        ):
            raise ValueError("strata require nonempty identifiers and positive sizes")
        if len(set(name for name, _ in strata)) != len(strata):
            raise ValueError("duplicate stratum")
        if type(self.pilot_per_stratum) is not int or self.pilot_per_stratum < 2:
            raise ValueError("pilot_per_stratum must be at least two")
        if type(self.seed) is not int:
            raise ValueError("seed must be an integer")
        minimum = sum(min(size, self.pilot_per_stratum + 2) for _, size in strata)
        if type(self.budget) is not int or not minimum <= self.budget <= sum(
            size for _, size in strata
        ):
            raise ValueError(
                "budget must cover the pilot and up to two follow-up units per stratum"
            )
        object.__setattr__(self, "strata", tuple(sorted(strata)))
