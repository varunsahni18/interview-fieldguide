from __future__ import annotations

class Solution:

    def removeDuplicates(self, nums: list[int]) -> int:
        """Keep one representative of each sorted run in place."""
        write_index = 0
        for value in nums:
            if write_index == 0 or value != nums[write_index - 1]:
                nums[write_index] = value
                write_index += 1
        return write_index
