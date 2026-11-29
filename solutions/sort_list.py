from __future__ import annotations

class ListNode:

    def __init__(self, val: int=0, next: ListNode | None=None) -> None:
        self.val, self.next = (val, next)

class Solution:

    def sortList(self, head: ListNode | None) -> ListNode | None:
        """Stable bottom-up merge sort, reusing existing nodes."""
        length, cursor = (0, head)
        while cursor:
            length += 1
            cursor = cursor.next

        def split(start: ListNode | None, size: int) -> ListNode | None:
            if start is None:
                return None
            for _ in range(size - 1):
                if start.next is None:
                    break
                start = start.next
            following = start.next
            start.next = None
            return following
        dummy = ListNode(0, head)
        width = 1
        while width < length:
            tail, current = (dummy, dummy.next)
            while current:
                left = current
                right = split(left, width)
                current = split(right, width)
                while left and right:
                    if left.val <= right.val:
                        tail.next, left = (left, left.next)
                    else:
                        tail.next, right = (right, right.next)
                    tail = tail.next
                tail.next = left if left else right
                while tail.next:
                    tail = tail.next
            width *= 2
        return dummy.next
