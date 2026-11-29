from __future__ import annotations
from bisect import bisect_left

class Solution:

    def lengthOfLIS(self, nums: list[int]) -> int:
        """Compute strict LIS length via minimal achievable tails."""
        tails: list[int] = []
        for value in nums:
            position = bisect_left(tails, value)
            if position == len(tails):
                tails.append(value)
            else:
                tails[position] = value
        return len(tails)
