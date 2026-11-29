from __future__ import annotations

class Solution:

    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        """Check duplicates using only the preceding k candidate values."""
        if k <= 0:
            return False
        recent_values: set[int] = set()
        for index, value in enumerate(nums):
            if value in recent_values:
                return True
            recent_values.add(value)
            if index >= k:
                recent_values.remove(nums[index - k])
        return False
