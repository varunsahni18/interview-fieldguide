from __future__ import annotations

class Solution:

    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        """Find the shortest positive-valued subarray reaching target."""
        left = window_sum = 0
        best_length = len(nums) + 1
        for right, value in enumerate(nums):
            window_sum += value
            while window_sum >= target:
                best_length = min(best_length, right - left + 1)
                window_sum -= nums[left]
                left += 1
        return 0 if best_length > len(nums) else best_length
