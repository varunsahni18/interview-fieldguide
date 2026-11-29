from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """Find the LCA of two present node identities without recursion."""
        parents = {root: None}
        pending = [root]
        while p not in parents or q not in parents:
            if not pending:
                raise ValueError('both targets must belong to the tree')
            node = pending.pop()
            for child in (node.left, node.right):
                if child:
                    parents[child] = node
                    pending.append(child)
        ancestors = set()
        current = p
        while current is not None:
            ancestors.add(current)
            current = parents[current]
        current = q
        while current not in ancestors:
            current = parents[current]
        return current
