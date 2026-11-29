from __future__ import annotations

class Solution:

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        """Return nondecreasing unlimited-supply combinations."""
        values = sorted(candidates)
        results: list[list[int]] = []
        path: list[int] = []

        def visit(start: int, remaining: int) -> None:
            if remaining == 0:
                results.append(path.copy())
                return
            for index in range(start, len(values)):
                value = values[index]
                if value > remaining:
                    break
                path.append(value)
                visit(index, remaining - value)
                path.pop()
        visit(0, target)
        return results
