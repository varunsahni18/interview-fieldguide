from __future__ import annotations

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """Capture interior O components in place."""
        if not board or not board[0]:
            return
        rows, columns = len(board), len(board[0])
        pending = []
        def mark(row: int, column: int) -> None:
            if board[row][column] == 'O':
                board[row][column] = '#'
                pending.append((row,column))
        for row in range(rows):
            mark(row,0)
            mark(row,columns-1)
        for column in range(columns):
            mark(0,column)
            mark(rows-1,column)
        while pending:
            row,column = pending.pop()
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr,nc = row+dr,column+dc
                if 0 <= nr < rows and 0 <= nc < columns:
                    mark(nr,nc)
        for row in range(rows):
            for column in range(columns):
                if board[row][column] == 'O':
                    board[row][column] = 'X'
                elif board[row][column] == '#':
                    board[row][column] = 'O'
