from __future__ import annotations

class TreeNode:
    """A binary-tree node with identity semantics."""
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right

from collections import deque

class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        """Compute arithmetic means in root-to-leaf level order."""
        queue = deque([root]) if root else deque()
        averages = []
        while queue:
            count = len(queue)
            total = 0
            for _ in range(count):
                node = queue.popleft()
                total += node.val
                for child in (node.left, node.right):
                    if child:
                        queue.append(child)
            averages.append(total / count)
        return averages
