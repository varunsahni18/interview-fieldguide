from __future__ import annotations

class Solution:

    def singleNumber(self, nums: list[int]) -> int:
        """Cancel pairs under the exact paired-occurrence contract."""
        unique = 0
        for value in nums:
            unique ^= value
        return unique
