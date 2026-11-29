from __future__ import annotations

class Solution:

    def isHappy(self, n: int) -> bool:
        """Detect the digit-square trajectory's cycle using Floyd's method."""

        def square_digit_sum(value: int) -> int:
            total = 0
            while value:
                value, digit = divmod(value, 10)
                total += digit * digit
            return total
        slow = n
        fast = square_digit_sum(n)
        while slow != fast:
            slow = square_digit_sum(slow)
            fast = square_digit_sum(square_digit_sum(fast))
        return slow == 1
