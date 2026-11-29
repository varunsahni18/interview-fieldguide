from __future__ import annotations

class ListNode:
    """A singly linked node; equality is identity-based."""
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        """Retain only values occurring exactly once in a sorted list."""
        sentinel = ListNode(0, head)
        before = sentinel
        current = head
        while current:
            if current.next and current.val == current.next.val:
                repeated = current.val
                while current and current.val == repeated:
                    current = current.next
                before.next = current
            else:
                before, current = current, current.next
        return sentinel.next
