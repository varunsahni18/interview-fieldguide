from __future__ import annotations

class Solution:

    def maxSubArray(self, nums: list[int]) -> int:
        """Return the best nonempty contiguous sum."""
        ending = best = nums[0]
        for index in range(1, len(nums)):
            value = nums[index]
            ending = max(value, ending + value)
            best = max(best, ending)
        return best
