from __future__ import annotations

class Solution:

    def rob(self, nums: list[int]) -> int:
        """Maximize the sum of nonadjacent nonnegative house values."""
        two_back = one_back = 0
        for value in nums:
            two_back, one_back = (one_back, max(one_back, two_back + value))
        return one_back
