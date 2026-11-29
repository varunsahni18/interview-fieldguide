from __future__ import annotations

class Solution:

    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        """Return the closed-interval union without changing caller data."""
        merged: list[list[int]] = []
        for start, end in sorted(intervals, key=lambda interval: interval[0]):
            if not merged or start > merged[-1][1]:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)
        return merged
