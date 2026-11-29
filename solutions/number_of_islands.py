from __future__ import annotations

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        """Count four-connected land components, consuming land markers."""
        if not grid or not grid[0]:
            return 0
        rows, columns = len(grid), len(grid[0])
        islands = 0
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] != '1':
                    continue
                islands += 1
                grid[row][column] = '0'
                pending = [(row, column)]
                while pending:
                    current_row, current_column = pending.pop()
                    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                        nr, nc = current_row+dr, current_column+dc
                        if 0 <= nr < rows and 0 <= nc < columns and grid[nr][nc] == '1':
                            grid[nr][nc] = '0'
                            pending.append((nr,nc))
        return islands
