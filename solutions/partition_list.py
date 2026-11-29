from __future__ import annotations

class ListNode:
    """A singly linked node; equality is identity-based."""
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        """Stably group nodes below x before nodes at least x."""
        less_sentinel, greater_sentinel = ListNode(), ListNode()
        less_tail, greater_tail = less_sentinel, greater_sentinel
        while head:
            following = head.next
            if head.val < x:
                less_tail.next = head
                less_tail = head
            else:
                greater_tail.next = head
                greater_tail = head
            head = following
        greater_tail.next = None
        less_tail.next = greater_sentinel.next
        return less_sentinel.next
