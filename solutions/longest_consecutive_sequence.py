from __future__ import annotations

class Solution:

    def longestConsecutive(self, nums: list[int]) -> int:
        """Expand each distinct consecutive run exactly from its minimum."""
        values = set(nums)
        longest = 0
        for start in values:
            if start - 1 in values:
                continue
            following = start + 1
            while following in values:
                following += 1
            longest = max(longest, following - start)
        return longest
