from __future__ import annotations

class Solution:

    def hammingWeight(self, n: int) -> int:
        """Count set bits of a nonnegative fixed-width integer."""
        count = 0
        while n:
            n &= n - 1
            count += 1
        return count
