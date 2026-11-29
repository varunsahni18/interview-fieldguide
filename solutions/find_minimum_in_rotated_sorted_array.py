from __future__ import annotations

class Solution:

    def findMin(self, nums: list[int]) -> int:
        """Find the minimum in a rotated strictly increasing array."""
        left, right = (0, len(nums) - 1)
        while left < right:
            middle = (left + right) // 2
            if nums[middle] > nums[right]:
                left = middle + 1
            else:
                right = middle
        return nums[left]
