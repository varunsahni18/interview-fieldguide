from __future__ import annotations

class ListNode:
    """A singly linked node; equality is identity-based."""
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        """Stably merge disjoint sorted lists, reusing their nodes."""
        sentinel = tail = ListNode()
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                tail.next, list1 = list1, list1.next
            else:
                tail.next, list2 = list2, list2.next
            tail = tail.next
        tail.next = list1 if list1 is not None else list2
        return sentinel.next
