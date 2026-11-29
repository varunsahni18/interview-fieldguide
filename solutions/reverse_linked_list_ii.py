from __future__ import annotations

class ListNode:
    """A singly linked node; equality is identity-based."""
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        """Reverse the inclusive one-based segment in place."""
        sentinel = ListNode(0, head)
        before = sentinel
        for _ in range(left - 1):
            before = before.next
        segment_tail = before.next
        for _ in range(right - left):
            moved = segment_tail.next
            segment_tail.next = moved.next
            moved.next = before.next
            before.next = moved
        return sentinel.next
