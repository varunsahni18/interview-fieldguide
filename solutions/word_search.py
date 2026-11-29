from __future__ import annotations
from collections import Counter

class Solution:

    def exist(self, board: list[list[str]], word: str) -> bool:
        """Check four-neighbor paths without changing the board."""
        if not word:
            return True
        if not board or not board[0]:
            return False
        rows, cols = (len(board), len(board[0]))
        counts = Counter((letter for row in board for letter in row))
        if Counter(word) - counts:
            return False
        if counts[word[0]] > counts[word[-1]]:
            word = word[::-1]
        visited: set[tuple[int, int]] = set()

        def search(row: int, col: int, index: int) -> bool:
            if not (0 <= row < rows and 0 <= col < cols):
                return False
            if (row, col) in visited or board[row][col] != word[index]:
                return False
            if index == len(word) - 1:
                return True
            visited.add((row, col))
            found = any((search(row + dr, col + dc, index + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))))
            visited.remove((row, col))
            return found
        return any((search(row, col, 0) for row in range(rows) for col in range(cols)))
