from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        """Sum decimal root-to-leaf digit numbers iteratively."""
        total = 0
        pending = [(root, root.val)] if root else []
        while pending:
            node, number = pending.pop()
            if node.left is None and node.right is None:
                total += number
            for child in (node.left, node.right):
                if child:
                    pending.append((child, number * 10 + child.val))
        return total
