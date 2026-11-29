from __future__ import annotations

class ListNode:
    """A singly linked node; equality is identity-based."""
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        """Rotate an acyclic list right, reusing all existing nodes."""
        if head is None or head.next is None:
            return head
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
        shift = k % length
        if shift == 0:
            return head
        tail.next = head
        new_tail = head
        for _ in range(length - shift - 1):
            new_tail = new_tail.next
        new_head = new_tail.next
        new_tail.next = None
        return new_head
