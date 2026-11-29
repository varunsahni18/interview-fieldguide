from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def getMinimumDifference(self, root: TreeNode | None) -> int:
        """Return the minimum gap in a BST containing at least two nodes."""
        stack = []
        previous = None
        minimum = float('inf')
        current = root
        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            if previous is not None:
                minimum = min(minimum, current.val - previous)
            previous = current.val
            current = current.right
        if minimum == float('inf'):
            raise ValueError('at least two nodes are required')
        return int(minimum)
