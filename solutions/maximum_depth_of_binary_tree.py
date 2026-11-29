from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        """Return maximum root-to-leaf node count without recursion."""
        if root is None:
            return 0
        maximum = 0
        pending = [(root, 1)]
        while pending:
            node, depth = pending.pop()
            maximum = max(maximum, depth)
            if node.left:
                pending.append((node.left, depth + 1))
            if node.right:
                pending.append((node.right, depth + 1))
        return maximum
