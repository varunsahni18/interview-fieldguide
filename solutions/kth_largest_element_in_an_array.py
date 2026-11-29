from __future__ import annotations
from random import randrange

class Solution:

    def findKthLargest(self, nums: list[int], k: int) -> int:
        """Select an occurrence rank without mutating caller data."""
        values = nums.copy()
        target = len(values) - k
        left, right = (0, len(values) - 1)
        while left <= right:
            pivot = values[randrange(left, right + 1)]
            smaller, current, larger = (left, left, right)
            while current <= larger:
                if values[current] < pivot:
                    values[smaller], values[current] = (values[current], values[smaller])
                    smaller += 1
                    current += 1
                elif values[current] > pivot:
                    values[current], values[larger] = (values[larger], values[current])
                    larger -= 1
                else:
                    current += 1
            if target < smaller:
                right = smaller - 1
            elif target > larger:
                left = larger + 1
            else:
                return values[target]
        raise ValueError('k must be a valid rank in a nonempty array')
