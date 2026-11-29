from __future__ import annotations

class Solution:

    def findPeakElement(self, nums: list[int]) -> int:
        """Return any strict local maximum under distinct adjacency."""
        left, right = (0, len(nums) - 1)
        while left < right:
            middle = (left + right) // 2
            if nums[middle] < nums[middle + 1]:
                left = middle + 1
            else:
                right = middle
        return left
