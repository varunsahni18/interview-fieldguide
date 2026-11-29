from __future__ import annotations

class TreeNode:

    def __init__(self, val: int=0, left: TreeNode | None=None, right: TreeNode | None=None) -> None:
        self.val, self.left, self.right = (val, left, right)

class Solution:

    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        """Build a balanced BST using index ranges, without array slices."""

        def build(start: int, stop: int) -> TreeNode | None:
            if start >= stop:
                return None
            middle = (start + stop) // 2
            return TreeNode(nums[middle], build(start, middle), build(middle + 1, stop))
        return build(0, len(nums))
