from __future__ import annotations

class Solution:

    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """Merge sorted prefixes into nums1's preallocated storage."""
        left_index, right_index = (m - 1, n - 1)
        write_index = m + n - 1
        while right_index >= 0:
            if left_index >= 0 and nums1[left_index] > nums2[right_index]:
                nums1[write_index] = nums1[left_index]
                left_index -= 1
            else:
                nums1[write_index] = nums2[right_index]
                right_index -= 1
            write_index -= 1
