from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

from collections import deque

class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        """Return alternating-direction level rows in linear total time."""
        queue = deque([root]) if root else deque()
        result = []
        reverse = False
        while queue:
            row = []
            for _ in range(len(queue)):
                node = queue.popleft()
                row.append(node.val)
                for child in (node.left, node.right):
                    if child:
                        queue.append(child)
            if reverse:
                row.reverse()
            result.append(row)
            reverse = not reverse
        return result
