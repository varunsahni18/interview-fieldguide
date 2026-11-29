from __future__ import annotations

class Solution:

    def reverseBits(self, n: int) -> int:
        """Reverse all 32 bits of an unsigned integer."""
        result = 0
        for _ in range(32):
            result = result << 1 | n & 1
            n >>= 1
        return result
