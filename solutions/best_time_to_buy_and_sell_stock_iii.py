from __future__ import annotations

class Solution:

    def maxProfit(self, prices: list[int]) -> int:
        """Maximize cash from at most two nonoverlapping transactions."""
        first_hold = second_hold = float('-inf')
        first_cash = second_cash = 0
        for price in prices:
            first_hold = max(first_hold, -price)
            first_cash = max(first_cash, first_hold + price)
            second_hold = max(second_hold, first_cash - price)
            second_cash = max(second_cash, second_hold + price)
        return int(second_cash)
