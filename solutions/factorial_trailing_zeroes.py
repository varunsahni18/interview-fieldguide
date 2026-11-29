from __future__ import annotations

class Solution:

    def trailingZeroes(self, n: int) -> int:
        """Count factors of five in n! without constructing the factorial."""
        zeroes = 0
        while n:
            n //= 5
            zeroes += n
        return zeroes
