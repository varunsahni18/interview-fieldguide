from __future__ import annotations

class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        """Return the minimum arrows needed for closed horizontal intervals."""
        arrows = 0
        position = None
        for start, end in sorted(points, key=lambda interval: interval[1]):
            if position is None or start > position:
                arrows += 1
                position = end
        return arrows
