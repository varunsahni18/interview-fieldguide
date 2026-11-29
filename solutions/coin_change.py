from __future__ import annotations

class Solution:

    def coinChange(self, coins: list[int], amount: int) -> int:
        """Return the minimum unlimited-supply coin count, or -1."""
        unreachable = amount + 1
        minimum = [0] + [unreachable] * amount
        for subtotal in range(1, amount + 1):
            for coin in coins:
                if coin <= subtotal:
                    minimum[subtotal] = min(minimum[subtotal], minimum[subtotal - coin] + 1)
        return -1 if minimum[amount] == unreachable else minimum[amount]
