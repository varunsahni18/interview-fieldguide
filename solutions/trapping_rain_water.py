from __future__ import annotations

class Solution:

    def trap(self, height: list[int]) -> int:
        """Sum trapped water between unit-width bars in constant space."""
        left, right = (0, len(height) - 1)
        left_maximum = right_maximum = water = 0
        while left <= right:
            if height[left] <= height[right]:
                left_maximum = max(left_maximum, height[left])
                water += left_maximum - height[left]
                left += 1
            else:
                right_maximum = max(right_maximum, height[right])
                water += right_maximum - height[right]
                right -= 1
        return water
