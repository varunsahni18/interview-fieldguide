from __future__ import annotations

class MinStack:
    """A stack with constant-time minimum queries."""
    def __init__(self) -> None:
        self._entries: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        minimum = min(val, self._entries[-1][1]) if self._entries else val
        self._entries.append((val, minimum))

    def pop(self) -> None:
        self._entries.pop()

    def top(self) -> int:
        return self._entries[-1][0]

    def getMin(self) -> int:
        return self._entries[-1][1]
