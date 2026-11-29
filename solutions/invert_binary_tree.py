from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        """Mirror a binary tree in place without recursive calls."""
        pending = [root] if root else []
        while pending:
            node = pending.pop()
            node.left, node.right = node.right, node.left
            if node.left:
                pending.append(node.left)
            if node.right:
                pending.append(node.right)
        return root
