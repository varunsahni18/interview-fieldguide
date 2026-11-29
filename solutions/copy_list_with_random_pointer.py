from __future__ import annotations

class Node:
    """Random-pointer list node with identity semantics."""
    def __init__(self, x: int, next: Node | None = None, random: Node | None = None) -> None:
        self.val, self.next, self.random = x, next, random

class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        """Clone a random-pointer list, restoring its temporarily changed links."""
        current = head
        while current:
            current.next = Node(current.val, current.next)
            current = current.next.next
        current = head
        while current:
            clone = current.next
            clone.random = current.random.next if current.random else None
            current = clone.next
        sentinel = tail = Node(0)
        current = head
        while current:
            clone = current.next
            current.next = clone.next
            tail.next = clone
            tail = clone
            current = current.next
        tail.next = None
        return sentinel.next
