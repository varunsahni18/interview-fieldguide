from __future__ import annotations

class Solution:

    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        """Return the best nonempty circular interval sum."""
        maximum_ending = minimum_ending = maximum = minimum = total = nums[0]
        for index in range(1, len(nums)):
            value = nums[index]
            maximum_ending = max(value, maximum_ending + value)
            minimum_ending = min(value, minimum_ending + value)
            maximum = max(maximum, maximum_ending)
            minimum = min(minimum, minimum_ending)
            total += value
        return maximum if maximum < 0 else max(maximum, total - minimum)
