from __future__ import annotations

class ListNode:
    """A singly linked node; equality is identity-based."""
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        """Reverse complete k-node groups in place, leaving a short suffix."""
        if k < 1:
            raise ValueError('k must be positive')
        sentinel = ListNode(0, head)
        before = sentinel
        while True:
            kth = before
            for _ in range(k):
                kth = kth.next
                if kth is None:
                    return sentinel.next
            after = kth.next
            previous, current = after, before.next
            while current is not after:
                following = current.next
                current.next = previous
                previous, current = current, following
            old_head = before.next
            before.next = kth
            before = old_head
