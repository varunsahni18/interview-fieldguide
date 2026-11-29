from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        """Check mirror symmetry of both shape and values."""
        if root is None:
            return True
        pending = [(root.left, root.right)]
        while pending:
            left, right = pending.pop()
            if left is None or right is None:
                if left is not right:
                    return False
            elif left.val != right.val:
                return False
            else:
                pending.extend([(left.left, right.right), (left.right, right.left)])
        return True
