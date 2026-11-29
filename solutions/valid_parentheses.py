from __future__ import annotations

class Solution:
    def isValid(self, s: str) -> bool:
        """Check well-nested bracket-only input."""
        opening_for = {')': '(', ']': '[', '}': '{'}
        stack: list[str] = []
        for bracket in s:
            if bracket in '([{':
                stack.append(bracket)
            elif not stack or stack.pop() != opening_for.get(bracket):
                return False
        return not stack
