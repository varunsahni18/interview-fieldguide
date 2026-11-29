from __future__ import annotations

class Solution:

    def generateParenthesis(self, n: int) -> list[str]:
        """Generate exactly the balanced length-2n strings."""
        results: list[str] = []
        path: list[str] = []

        def visit(opened: int, closed: int) -> None:
            if closed == n:
                results.append(''.join(path))
                return
            if opened < n:
                path.append('(')
                visit(opened + 1, closed)
                path.pop()
            if closed < opened:
                path.append(')')
                visit(opened, closed + 1)
                path.pop()
        visit(0, 0)
        return results
