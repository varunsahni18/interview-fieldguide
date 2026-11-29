from __future__ import annotations

class Solution:

    def removeDuplicates(self, nums: list[int]) -> int:
        """Retain at most two occurrences of each sorted value."""
        write_index = 0
        for value in nums:
            if write_index < 2 or value != nums[write_index - 2]:
                nums[write_index] = value
                write_index += 1
        return write_index
