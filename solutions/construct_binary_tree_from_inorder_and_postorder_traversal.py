from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        """Reconstruct a distinct-value tree without recursive slicing."""
        if not postorder:
            return None
        root = TreeNode(postorder[-1])
        ancestors = [root]
        inorder_index = len(inorder) - 1
        for index in range(len(postorder) - 2, -1, -1):
            node = TreeNode(postorder[index])
            parent = ancestors[-1]
            if parent.val != inorder[inorder_index]:
                parent.right = node
            else:
                while ancestors and ancestors[-1].val == inorder[inorder_index]:
                    parent = ancestors.pop()
                    inorder_index -= 1
                parent.left = node
            ancestors.append(node)
        return root
