"""Resumable two-stage sampling with a fixed global observation budget."""

from .adaptive_quota import followup_quotas
from .design_estimate import combine_estimates, stratum_estimate
from .sampling_journal import SampleObservation, SampleRequest
from .stratified_state import StratumState


class StratifiedRun:
    def __init__(self, design):
        self.design = design
        self._states = {
            name: StratumState(name, size, design) for name, size in design.strata
        }
        self._names = tuple(self._states)
        self._stage = "pilot"
        self._cursor = 0
        self._outstanding = None
        self._journal = []

    @classmethod
    def restore(cls, design, observations):
        run = cls(design)
        for observation in observations:
            if (
                not isinstance(observation, SampleObservation)
                or observation.request != run.next_request()
            ):
                raise ValueError(
                    "journal does not match deterministic sampling requests"
                )
            run.observe(observation.request, observation.value)
        return run

    @property
    def journal(self):
        return tuple(self._journal)

    def _start_followup(self):
        remaining = {
            key: state.size - state.pilot.count for key, state in self._states.items()
        }
        variance = {key: state.pilot.variance for key, state in self._states.items()}
        quotas = followup_quotas(
            remaining, variance, self.design.budget - len(self._journal)
        )
        for key, quota in quotas.items():
            self._states[key].followup_target = quota
        self._stage = "followup"
        self._cursor = 0

    def next_request(self):
        """Return the same unit until its observation is recorded."""
        if self._outstanding is not None:
            return self._outstanding
        while self._stage != "complete":
            while self._cursor < len(self._names):
                key = self._names[self._cursor]
                state = self._states[key]
                if state.needs(self._stage):
                    self._outstanding = SampleRequest(
                        len(self._journal), self._stage, key, state.draws.draw()
                    )
                    return self._outstanding
                self._cursor += 1
            if self._stage == "pilot":
                self._start_followup()
            else:
                self._stage = "complete"
        return None

    def observe(self, request, value):
        if self._outstanding is None or request != self._outstanding:
            raise ValueError("observation does not match the outstanding request")
        self._states[request.stratum].record(request.stage, value)
        self._journal.append(SampleObservation(request, value))
        self._outstanding = None

    def estimate(self):
        if self.next_request() is not None:
            raise ValueError("finish all planned observations before estimating")
        return combine_estimates(
            {
                key: stratum_estimate(state.size, state.pilot, state.followup)
                for key, state in self._states.items()
            }
        )


def run_stratified(design, observe):
    """Sample by calling ``observe(stratum, zero_based_unit)`` on demand."""
    run = StratifiedRun(design)
    while (request := run.next_request()) is not None:
        run.observe(request, observe(request.stratum, request.unit))
    return run.estimate()
