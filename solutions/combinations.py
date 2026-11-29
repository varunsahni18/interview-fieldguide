from __future__ import annotations

class Solution:

    def combine(self, n: int, k: int) -> list[list[int]]:
        """Enumerate size-k subsets of 1..n in lexicographic order."""
        results: list[list[int]] = []
        path: list[int] = []

        def visit(start: int) -> None:
            remaining = k - len(path)
            if remaining == 0:
                results.append(path.copy())
                return
            for value in range(start, n - remaining + 2):
                path.append(value)
                visit(value + 1)
                path.pop()
        if 0 <= k <= n:
            visit(1)
        return results
