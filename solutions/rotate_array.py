from __future__ import annotations

class Solution:

    def rotate(self, nums: list[int], k: int) -> None:
        """Rotate nums right in place with constant auxiliary storage."""
        if not nums:
            return
        shift = k % len(nums)
        if shift == 0:
            return

        def reverse_range(left: int, right: int) -> None:
            while left < right:
                nums[left], nums[right] = (nums[right], nums[left])
                left += 1
                right -= 1
        reverse_range(0, len(nums) - 1)
        reverse_range(0, shift - 1)
        reverse_range(shift, len(nums) - 1)
