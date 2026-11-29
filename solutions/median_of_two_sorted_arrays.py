from __future__ import annotations

class Solution:

    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        """Find the median using a balanced partition, without merging."""
        if len(nums1) > len(nums2):
            nums1, nums2 = (nums2, nums1)
        first_size, second_size = (len(nums1), len(nums2))
        left_size = (first_size + second_size + 1) // 2
        left, right = (0, first_size)
        while left <= right:
            first_count = (left + right) // 2
            second_count = left_size - first_count
            first_left = nums1[first_count - 1] if first_count else float('-inf')
            first_right = nums1[first_count] if first_count < first_size else float('inf')
            second_left = nums2[second_count - 1] if second_count else float('-inf')
            second_right = nums2[second_count] if second_count < second_size else float('inf')
            if first_left > second_right:
                right = first_count - 1
            elif second_left > first_right:
                left = first_count + 1
            elif (first_size + second_size) % 2:
                return float(max(first_left, second_left))
            else:
                return (max(first_left, second_left) + min(first_right, second_right)) / 2
        raise ValueError('Inputs must be sorted and have a nonempty union')
