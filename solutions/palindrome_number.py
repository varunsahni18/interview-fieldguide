from __future__ import annotations

class Solution:

    def isPalindrome(self, x: int) -> bool:
        """Compare decimal digit halves without converting to text."""
        if x < 0 or (x != 0 and x % 10 == 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        return x == reversed_half or x == reversed_half // 10
