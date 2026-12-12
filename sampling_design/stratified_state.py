"""Track the two observation phases for each finite stratum."""

from .online_moments import Moments
from .population_draw import PopulationDraw


class StratumState:
    def __init__(self, name, size, design):
        self.size = size
        self.draws = PopulationDraw(size, design.seed, name)
        self.pilot_target = min(size, design.pilot_per_stratum)
        self.followup_target = 0
        self.pilot = Moments()
        self.followup = Moments()

    def needs(self, stage):
        if stage == "pilot":
            return self.pilot.count < self.pilot_target
        return self.followup.count < self.followup_target

    def record(self, stage, value):
        (self.pilot if stage == "pilot" else self.followup).add(value)
