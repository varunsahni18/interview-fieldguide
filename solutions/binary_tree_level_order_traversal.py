from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        """Group all binary-tree values by depth, left to right."""
        queue = deque([root]) if root else deque()
        result = []
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                for child in (node.left, node.right):
                    if child:
                        queue.append(child)
            result.append(level)
        return result
