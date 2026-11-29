from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        """Check for a root-to-leaf sum with iterative traversal."""
        pending = [(root, root.val)] if root else []
        while pending:
            node, total = pending.pop()
            if node.left is None and node.right is None and total == targetSum:
                return True
            for child in (node.left, node.right):
                if child:
                    pending.append((child, total + child.val))
        return False
