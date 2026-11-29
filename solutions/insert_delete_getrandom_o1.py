from __future__ import annotations
import random

class RandomizedSet:
    """A mutable integer set with expected constant-time random sampling."""

    def __init__(self) -> None:
        self._values: list[int] = []
        self._positions: dict[int, int] = {}

    def insert(self, val: int) -> bool:
        if val in self._positions:
            return False
        self._positions[val] = len(self._values)
        self._values.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self._positions:
            return False
        removed_index = self._positions[val]
        last_value = self._values[-1]
        self._values[removed_index] = last_value
        self._positions[last_value] = removed_index
        self._values.pop()
        del self._positions[val]
        return True

    def getRandom(self) -> int:
        if not self._values:
            raise IndexError('cannot sample an empty set')
        return random.choice(self._values)
