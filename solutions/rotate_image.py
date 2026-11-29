from __future__ import annotations

class Solution:

    def rotate(self, matrix: list[list[int]]) -> None:
        """Rotate a square matrix clockwise in place."""
        side = len(matrix)
        for row in range(side):
            for column in range(row + 1, side):
                matrix[row][column], matrix[column][row] = (matrix[column][row], matrix[row][column])
        for row in matrix:
            row.reverse()
