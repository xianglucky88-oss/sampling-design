"""Lazy Fisher–Yates draws from integer-indexed strata."""

from hashlib import sha256
from random import Random


class PopulationDraw:
    def __init__(self, size, seed, stratum):
        digest = sha256(f"{seed}:{stratum}".encode("utf-8", "surrogatepass")).digest()
        self._random = Random(int.from_bytes(digest, "big"))
        self._remaining = size
        self._swaps = {}

    def draw(self):
        if self._remaining == 0:
            raise IndexError("stratum exhausted")
        chosen = self._random.randrange(self._remaining)
        last = self._remaining - 1
        value = self._swaps.get(chosen, chosen)
        replacement = self._swaps.pop(last, last)
        if chosen != last:
            self._swaps[chosen] = replacement
        self._remaining = last
        return value
