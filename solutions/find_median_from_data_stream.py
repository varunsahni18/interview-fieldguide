from __future__ import annotations
import heapq

class MedianFinder:
    """Maintain the exact median of an insertion-only integer stream."""

    def __init__(self) -> None:
        self._lower: list[int] = []
        self._upper: list[int] = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self._lower, -num)
        heapq.heappush(self._upper, -heapq.heappop(self._lower))
        if len(self._upper) > len(self._lower):
            heapq.heappush(self._lower, -heapq.heappop(self._upper))

    def findMedian(self) -> float:
        if not self._lower:
            raise ValueError('Median requires at least one value')
        if len(self._lower) > len(self._upper):
            return float(-self._lower[0])
        return (-self._lower[0] + self._upper[0]) / 2
