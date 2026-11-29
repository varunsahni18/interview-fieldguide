from __future__ import annotations

class Solution:

    def removeElement(self, nums: list[int], val: int) -> int:
        """Compact retained elements and return their logical length."""
        write_index = 0
        for value in nums:
            if value != val:
                nums[write_index] = value
                write_index += 1
        return write_index
