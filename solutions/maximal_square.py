from __future__ import annotations

class Solution:

    def maximalSquare(self, matrix: list[list[str]]) -> int:
        """Find the largest square with the shorter rolling dimension."""
        if not matrix or not matrix[0]:
            return 0
        rows, cols = (len(matrix), len(matrix[0]))
        transpose = cols > rows
        width, height = (min(rows, cols), max(rows, cols))
        sides = [0] * (width + 1)
        best_side = 0
        for scan_index in range(height):
            diagonal = 0
            for position in range(1, width + 1):
                value = matrix[position - 1][scan_index] if transpose else matrix[scan_index][position - 1]
                above = sides[position]
                sides[position] = 1 + min(above, sides[position - 1], diagonal) if value == '1' else 0
                best_side = max(best_side, sides[position])
                diagonal = above
        return best_side * best_side
