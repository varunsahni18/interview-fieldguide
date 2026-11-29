from __future__ import annotations

class Solution:

    def convert(self, s: str, numRows: int) -> str:
        """Read the down/up row traversal without constructing empty cells."""
        if numRows <= 1 or numRows >= len(s):
            return s
        rows: list[list[str]] = [[] for _ in range(numRows)]
        row = 0
        direction = 1
        for character in s:
            rows[row].append(character)
            if row == 0:
                direction = 1
            elif row == numRows - 1:
                direction = -1
            row += direction
        return ''.join((''.join(characters) for characters in rows))
