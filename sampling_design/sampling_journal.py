"""Portable typed protocol for requesting and recording sample units."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SampleRequest:
    sequence: int
    stage: str
    stratum: str
    unit: int


@dataclass(frozen=True, slots=True)
class SampleObservation:
    request: SampleRequest
    value: float
