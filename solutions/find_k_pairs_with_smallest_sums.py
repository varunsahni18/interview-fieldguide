from __future__ import annotations
import heapq

class Solution:

    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        """Merge sorted implicit pair-sum rows without building their product."""
        if not nums1 or not nums2 or k <= 0:
            return []
        heap = [(nums1[row] + nums2[0], row, 0) for row in range(min(k, len(nums1)))]
        heapq.heapify(heap)
        results: list[list[int]] = []
        while heap and len(results) < k:
            _, row, col = heapq.heappop(heap)
            results.append([nums1[row], nums2[col]])
            if col + 1 < len(nums2):
                heapq.heappush(heap, (nums1[row] + nums2[col + 1], row, col + 1))
        return results
