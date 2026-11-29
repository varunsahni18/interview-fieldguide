from __future__ import annotations

class Solution:

    def isValidSudoku(self, board: list[list[str]]) -> bool:
        """Check duplicate constraints on a standard 9-by-9 partial board."""
        rows = [0] * 9
        columns = [0] * 9
        boxes = [0] * 9
        for row in range(9):
            for column in range(9):
                digit = board[row][column]
                if digit == '.':
                    continue
                bit = 1 << int(digit) - 1
                box = row // 3 * 3 + column // 3
                if rows[row] & bit or columns[column] & bit or boxes[box] & bit:
                    return False
                rows[row] |= bit
                columns[column] |= bit
                boxes[box] |= bit
        return True
