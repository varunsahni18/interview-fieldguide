from __future__ import annotations

class Solution:

    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        """Insert a closed interval into sorted disjoint intervals."""
        result: list[list[int]] = []
        index = 0
        new_start, new_end = newInterval
        while index < len(intervals) and intervals[index][1] < new_start:
            result.append(intervals[index].copy())
            index += 1
        while index < len(intervals) and intervals[index][0] <= new_end:
            new_start = min(new_start, intervals[index][0])
            new_end = max(new_end, intervals[index][1])
            index += 1
        result.append([new_start, new_end])
        while index < len(intervals):
            result.append(intervals[index].copy())
            index += 1
        return result
