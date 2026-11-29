from __future__ import annotations

class Solution:

    def maxProfit(self, prices: list[int]) -> int:
        """Return the best profit using at most one buy followed by a sale."""
        minimum_price = float('inf')
        best_profit = 0
        for price in prices:
            minimum_price = min(minimum_price, price)
            best_profit = max(best_profit, price - minimum_price)
        return int(best_profit)
