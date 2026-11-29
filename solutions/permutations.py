from __future__ import annotations

class Solution:

    def permute(self, nums: list[int]) -> list[list[int]]:
        """Return all permutations without mutating the caller's list."""
        values = nums.copy()
        results: list[list[int]] = []

        def visit(position: int) -> None:
            if position == len(values):
                results.append(values.copy())
                return
            for candidate in range(position, len(values)):
                values[position], values[candidate] = (values[candidate], values[position])
                visit(position + 1)
                values[position], values[candidate] = (values[candidate], values[position])
        visit(0)
        return results
