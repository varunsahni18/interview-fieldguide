from __future__ import annotations

class Solution:

    def setZeroes(self, matrix: list[list[int]]) -> None:
        """Zero rows and columns triggered by original zeroes, in place."""
        if not matrix or not matrix[0]:
            return
        rows, columns = (len(matrix), len(matrix[0]))
        first_row_zero = any((value == 0 for value in matrix[0]))
        first_column_zero = any((matrix[row][0] == 0 for row in range(rows)))
        for row in range(1, rows):
            for column in range(1, columns):
                if matrix[row][column] == 0:
                    matrix[row][0] = 0
                    matrix[0][column] = 0
        for row in range(1, rows):
            for column in range(1, columns):
                if matrix[row][0] == 0 or matrix[0][column] == 0:
                    matrix[row][column] = 0
        if first_row_zero:
            for column in range(columns):
                matrix[0][column] = 0
        if first_column_zero:
            for row in range(rows):
                matrix[row][0] = 0
