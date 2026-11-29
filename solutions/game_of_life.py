from __future__ import annotations

class Solution:

    def gameOfLife(self, board: list[list[int]]) -> None:
        """Apply one synchronous finite-board Life generation in place."""
        if not board or not board[0]:
            return
        rows, columns = (len(board), len(board[0]))
        for row in range(rows):
            for column in range(columns):
                live_neighbors = 0
                for row_step in (-1, 0, 1):
                    for column_step in (-1, 0, 1):
                        if row_step == column_step == 0:
                            continue
                        neighbor_row, neighbor_column = (row + row_step, column + column_step)
                        if 0 <= neighbor_row < rows and 0 <= neighbor_column < columns:
                            live_neighbors += board[neighbor_row][neighbor_column] & 1
                if live_neighbors == 3 or (live_neighbors == 2 and board[row][column] & 1):
                    board[row][column] |= 2
        for row in range(rows):
            for column in range(columns):
                board[row][column] >>= 1
