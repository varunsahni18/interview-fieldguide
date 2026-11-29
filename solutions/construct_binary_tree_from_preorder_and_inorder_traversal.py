from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        """Reconstruct a valid distinct-value tree iteratively."""
        if not preorder:
            return None
        root = TreeNode(preorder[0])
        ancestors = [root]
        inorder_index = 0
        for index in range(1, len(preorder)):
            node = TreeNode(preorder[index])
            parent = ancestors[-1]
            if parent.val != inorder[inorder_index]:
                parent.left = node
            else:
                while ancestors and ancestors[-1].val == inorder[inorder_index]:
                    parent = ancestors.pop()
                    inorder_index += 1
                parent.right = node
            ancestors.append(node)
        return root
