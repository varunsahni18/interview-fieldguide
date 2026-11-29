from __future__ import annotations

class Solution:

    def maxArea(self, height: list[int]) -> int:
        """Find the largest container by discarding the shorter endpoint."""
        left, right = (0, len(height) - 1)
        best_area = 0
        while left < right:
            best_area = max(best_area, (right - left) * min(height[left], height[right]))
            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1
        return best_area
