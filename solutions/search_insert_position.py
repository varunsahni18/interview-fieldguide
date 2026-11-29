from __future__ import annotations

class Solution:

    def searchInsert(self, nums: list[int], target: int) -> int:
        """Return the first index whose value is at least target."""
        left, right = (0, len(nums))
        while left < right:
            middle = (left + right) // 2
            if nums[middle] < target:
                left = middle + 1
            else:
                right = middle
        return left
