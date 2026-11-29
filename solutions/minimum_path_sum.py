from __future__ import annotations

class Solution:

    def minPathSum(self, grid: list[list[int]]) -> int:
        """Find a right/down minimum using the shorter working dimension."""
        rows, cols = (len(grid), len(grid[0]))
        transpose = cols > rows
        width, height = (min(rows, cols), max(rows, cols))
        costs = [float('inf')] * width
        costs[0] = 0
        for scan_index in range(height):
            for position in range(width):
                value = grid[position][scan_index] if transpose else grid[scan_index][position]
                left = costs[position - 1] if position else float('inf')
                costs[position] = value + min(costs[position], left)
        return int(costs[-1])
