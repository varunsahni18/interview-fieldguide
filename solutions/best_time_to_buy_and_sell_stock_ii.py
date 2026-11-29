from __future__ import annotations

class Solution:

    def maxProfit(self, prices: list[int]) -> int:
        """Return maximum profit with unlimited fee-free transactions."""
        profit = 0
        for day in range(1, len(prices)):
            profit += max(0, prices[day] - prices[day - 1])
        return profit
