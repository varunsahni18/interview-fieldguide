from __future__ import annotations

class ListNode:
    """A singly linked node; equality is identity-based."""
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        """Remove a valid one-based reverse-position node in one forward pass."""
        sentinel = ListNode(0, head)
        slow = fast = sentinel
        for _ in range(n):
            fast = fast.next
        while fast.next is not None:
            slow, fast = slow.next, fast.next
        slow.next = slow.next.next
        return sentinel.next
