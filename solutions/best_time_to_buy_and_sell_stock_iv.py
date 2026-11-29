from __future__ import annotations

class Solution:

    def maxProfit(self, k: int, prices: list[int]) -> int:
        """Maximize at-most-k profit with a large-budget fast path."""
        if k <= 0 or len(prices) < 2:
            return 0
        if k >= len(prices) // 2:
            return sum((max(0, prices[index] - prices[index - 1]) for index in range(1, len(prices))))
        cash = [0] * (k + 1)
        hold = [float('-inf')] * (k + 1)
        for price in prices:
            for transaction in range(k, 0, -1):
                cash[transaction] = max(cash[transaction], hold[transaction] + price)
                hold[transaction] = max(hold[transaction], cash[transaction - 1] - price)
        return int(cash[k])
