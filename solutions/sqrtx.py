from __future__ import annotations

class Solution:

    def mySqrt(self, x: int) -> int:
        """Return floor(sqrt(x)) using exact integer comparisons."""
        if x < 2:
            return x
        left, right, answer = (1, x, 1)
        while left <= right:
            middle = (left + right) // 2
            if middle <= x // middle:
                answer = middle
                left = middle + 1
            else:
                right = middle - 1
        return answer
