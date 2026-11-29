from __future__ import annotations

class Solution:

    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """Return all exclusion products without division or helper arrays."""
        products = [1] * len(nums)
        prefix_product = 1
        for index, value in enumerate(nums):
            products[index] = prefix_product
            prefix_product *= value
        suffix_product = 1
        for index in range(len(nums) - 1, -1, -1):
            products[index] *= suffix_product
            suffix_product *= nums[index]
        return products
