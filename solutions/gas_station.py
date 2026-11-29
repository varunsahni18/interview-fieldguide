from __future__ import annotations

class Solution:

    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        """Return a feasible start for an empty initial tank, or -1."""
        total_balance = current_balance = candidate_start = 0
        for index, (available, required) in enumerate(zip(gas, cost)):
            difference = available - required
            total_balance += difference
            current_balance += difference
            if current_balance < 0:
                candidate_start = index + 1
                current_balance = 0
        return candidate_start if gas and total_balance >= 0 else -1
