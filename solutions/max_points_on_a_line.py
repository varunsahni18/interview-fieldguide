from __future__ import annotations
from math import gcd

class Solution:

    def maxPoints(self, points: list[list[int]]) -> int:
        """Count collinear distinct points using exact slope keys."""
        best = min(1, len(points))
        for anchor in range(len(points)):
            slopes: dict[tuple[int, int], int] = {}
            x, y = points[anchor]
            for index in range(anchor + 1, len(points)):
                dx, dy = (points[index][0] - x, points[index][1] - y)
                divisor = gcd(abs(dx), abs(dy))
                dx, dy = (dx // divisor, dy // divisor)
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = (-dx, -dy)
                key = (dy, dx)
                slopes[key] = slopes.get(key, 0) + 1
                best = max(best, slopes[key] + 1)
        return best
