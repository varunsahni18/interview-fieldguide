from __future__ import annotations

class Node:
    """Binary node with a same-level successor link."""
    def __init__(self, val: int = 0, left: Node | None = None, right: Node | None = None, next: Node | None = None) -> None:
        self.val, self.left, self.right, self.next = val, left, right, next

class Solution:
    def connect(self, root: Node | None) -> Node | None:
        """Populate every horizontal successor using constant live storage."""
        if root:
            root.next = None
        level = root
        while level:
            sentinel = tail = Node()
            current = level
            while current:
                for child in (current.left, current.right):
                    if child:
                        tail.next = child
                        tail = child
                current = current.next
            tail.next = None
            level = sentinel.next
        return root
