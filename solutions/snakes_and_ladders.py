from __future__ import annotations

from collections import deque

class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        """Find minimum throws on a boustrophedon board with single jumps."""
        side = len(board)
        goal = side * side
        def destination(square: int) -> int:
            row_from_bottom, column = divmod(square - 1, side)
            if row_from_bottom % 2:
                column = side - 1 - column
            value = board[side - 1 - row_from_bottom][column]
            return square if value == -1 else value
        queue = deque([(1,0)])
        visited = {1}
        while queue:
            square, throws = queue.popleft()
            if square == goal:
                return throws
            for landing in range(square+1, min(square+6,goal)+1):
                following = destination(landing)
                if following not in visited:
                    visited.add(following)
                    queue.append((following,throws+1))
        return -1
