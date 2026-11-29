from __future__ import annotations

class Solution:

    def minDistance(self, word1: str, word2: str) -> int:
        """Compute unit-cost insertion/deletion/replacement distance."""
        if len(word2) > len(word1):
            word1, word2 = (word2, word1)
        costs = list(range(len(word2) + 1))
        for row, first_character in enumerate(word1, 1):
            diagonal = costs[0]
            costs[0] = row
            for col, second_character in enumerate(word2, 1):
                above = costs[col]
                if first_character == second_character:
                    costs[col] = diagonal
                else:
                    costs[col] = 1 + min(above, costs[col - 1], diagonal)
                diagonal = above
        return costs[-1]
