from __future__ import annotations

class Solution:

    def myPow(self, x: float, n: int) -> float:
        """Compute an integer power using iterative binary exponentiation."""
        if n < 0:
            x, n = (1.0 / x, -n)
        result = 1.0
        while n:
            if n & 1:
                result *= x
            x *= x
            n >>= 1
        return result
