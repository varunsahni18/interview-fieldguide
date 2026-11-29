from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        """Count nodes of a complete binary tree in logarithmic-squared time."""
        def left_height(node: TreeNode | None) -> int:
            height = 0
            while node:
                height += 1
                node = node.left
            return height
        count = 0
        while root:
            left = left_height(root.left)
            right = left_height(root.right)
            if left == right:
                count += 1 << left
                root = root.right
            else:
                count += 1 << right
                root = root.left
        return count
