from __future__ import annotations

class Solution:

    def canJump(self, nums: list[int]) -> bool:
        """Decide whether the final index lies in the reachable prefix."""
        if not nums:
            return False
        furthest_reachable = 0
        for index, jump_limit in enumerate(nums):
            if index > furthest_reachable:
                return False
            furthest_reachable = max(furthest_reachable, index + jump_limit)
            if furthest_reachable >= len(nums) - 1:
                return True
        return False
