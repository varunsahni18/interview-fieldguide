from __future__ import annotations

class Solution:

    def majorityElement(self, nums: list[int]) -> int:
        """Return the guaranteed strict majority using vote cancellation."""
        candidate = balance = 0
        for value in nums:
            if balance == 0:
                candidate = value
            balance += 1 if value == candidate else -1
        return candidate
