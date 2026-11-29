from __future__ import annotations

class Solution:

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """Return distinct original indices using a one-pass complement map."""
        earlier_indices: dict[int, int] = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in earlier_indices:
                return [earlier_indices[complement], index]
            earlier_indices[value] = index
        return []
