from __future__ import annotations

class Solution:

    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        """Search a globally row-major sorted rectangular matrix."""
        if not matrix or not matrix[0]:
            return False
        rows, cols = (len(matrix), len(matrix[0]))
        left, right = (0, rows * cols)
        while left < right:
            middle = (left + right) // 2
            if matrix[middle // cols][middle % cols] < target:
                left = middle + 1
            else:
                right = middle
        return left < rows * cols and matrix[left // cols][left % cols] == target
