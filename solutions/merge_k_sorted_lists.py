from __future__ import annotations

class ListNode:

    def __init__(self, val: int=0, next: ListNode | None=None) -> None:
        self.val, self.next = (val, next)
import heapq
from itertools import count

class Solution:

    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        """Merge disjoint sorted chains by reusing their nodes."""
        sequence = count()
        heap = [(node.val, next(sequence), node) for node in lists if node]
        heapq.heapify(heap)
        dummy = ListNode()
        tail = dummy
        while heap:
            _, _, node = heapq.heappop(heap)
            following = node.next
            tail.next = node
            tail = node
            if following:
                heapq.heappush(heap, (following.val, next(sequence), following))
        tail.next = None
        return dummy.next
