from __future__ import annotations

class Solution:

    def climbStairs(self, n: int) -> int:
        """Count ordered routes using one- and two-step moves."""
        previous, current = (1, 1)
        for _ in range(n):
            previous, current = (current, previous + current)
        return previous
