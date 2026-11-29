from __future__ import annotations

class Solution:

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        """Return unique zero-sum value triples without mutating nums."""
        ordered = sorted(nums)
        triples: list[list[int]] = []
        for anchor in range(len(ordered) - 2):
            if anchor and ordered[anchor] == ordered[anchor - 1]:
                continue
            if ordered[anchor] > 0:
                break
            left, right = (anchor + 1, len(ordered) - 1)
            while left < right:
                total = ordered[anchor] + ordered[left] + ordered[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    triples.append([ordered[anchor], ordered[left], ordered[right]])
                    low, high = (ordered[left], ordered[right])
                    while left < right and ordered[left] == low:
                        left += 1
                    while left < right and ordered[right] == high:
                        right -= 1
        return triples
