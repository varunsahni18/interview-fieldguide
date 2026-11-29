from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

class BSTIterator:
    """A lazy inorder iterator over an unchanged BST."""
    def __init__(self, root: TreeNode | None) -> None:
        self._pending: list[TreeNode] = []
        self._push_left(root)

    def _push_left(self, node: TreeNode | None) -> None:
        while node:
            self._pending.append(node)
            node = node.left

    def next(self) -> int:
        node = self._pending.pop()
        self._push_left(node.right)
        return node.val

    def hasNext(self) -> bool:
        return bool(self._pending)
