from __future__ import annotations

class Solution:

    def totalNQueens(self, n: int) -> int:
        """Count legal boards without materializing them."""
        full_mask = (1 << n) - 1

        def count(columns: int, left_attacks: int, right_attacks: int) -> int:
            if columns == full_mask:
                return 1
            available = full_mask & ~(columns | left_attacks | right_attacks)
            total = 0
            while available:
                position = available & -available
                available ^= position
                total += count(columns | position, (left_attacks | position) << 1 & full_mask, (right_attacks | position) >> 1)
            return total
        return count(0, 0, 0)
