from __future__ import annotations

class Solution:

    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        """Return one-based distinct indices summing to target."""
        left, right = (0, len(numbers) - 1)
        while left < right:
            pair_sum = numbers[left] + numbers[right]
            if pair_sum == target:
                return [left + 1, right + 1]
            if pair_sum < target:
                left += 1
            else:
                right -= 1
        return []
