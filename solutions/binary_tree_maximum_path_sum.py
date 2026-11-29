from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        """Return the maximum sum of a nonempty simple tree path."""
        if root is None:
            raise ValueError('a nonempty tree is required')
        gains = {None: 0}
        best = float('-inf')
        pending = [(root, False)]
        while pending:
            node, ready = pending.pop()
            if ready:
                left = max(0, gains[node.left])
                right = max(0, gains[node.right])
                best = max(best, node.val + left + right)
                gains[node] = node.val + max(left, right)
            else:
                pending.append((node, True))
                for child in (node.left, node.right):
                    if child:
                        pending.append((child, False))
        return int(best)
