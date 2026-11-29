from __future__ import annotations

class Solution:

    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        """Retain the shared binary prefix of inclusive bounds."""
        shifts = 0
        while left != right:
            left >>= 1
            right >>= 1
            shifts += 1
        return left << shifts
