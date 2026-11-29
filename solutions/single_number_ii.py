from __future__ import annotations

class Solution:

    def singleNumber(self, nums: list[int]) -> int:
        """Find the singleton among triples using 32 parallel counters."""
        ones = twos = 0
        mask = (1 << 32) - 1
        for value in nums:
            value &= mask
            ones = (ones ^ value) & ~twos
            twos = (twos ^ value) & ~ones
        return ones if ones < 1 << 31 else ones - (1 << 32)
