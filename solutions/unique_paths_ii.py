from __future__ import annotations

class Solution:

    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        """Count right/down routes with the shorter rolling dimension."""
        rows, cols = (len(obstacleGrid), len(obstacleGrid[0]))
        transpose = cols > rows
        width, height = (min(rows, cols), max(rows, cols))
        ways = [0] * width
        ways[0] = 1
        for scan_index in range(height):
            for position in range(width):
                blocked = obstacleGrid[position][scan_index] if transpose else obstacleGrid[scan_index][position]
                if blocked:
                    ways[position] = 0
                elif position:
                    ways[position] += ways[position - 1]
        return ways[-1]
