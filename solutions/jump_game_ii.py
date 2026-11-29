from __future__ import annotations

class Solution:

    def jump(self, nums: list[int]) -> int:
        """Return minimum jumps, or -1 when the destination is unreachable."""
        if not nums:
            return -1
        jumps = current_end = furthest = 0
        for index in range(len(nums) - 1):
            if index > furthest:
                return -1
            furthest = max(furthest, index + nums[index])
            if index == current_end:
                if furthest == current_end:
                    return -1
                jumps += 1
                current_end = furthest
                if current_end >= len(nums) - 1:
                    return jumps
        return jumps
