from __future__ import annotations

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        """Evaluate valid postfix integer arithmetic with truncating division."""
        stack: list[int] = []
        for token in tokens:
            if token not in ('+', '-', '*', '/'):
                stack.append(int(token))
                continue
            right = stack.pop()
            left = stack.pop()
            if token == '+':
                value = left + right
            elif token == '-':
                value = left - right
            elif token == '*':
                value = left * right
            else:
                quotient = abs(left) // abs(right)
                value = -quotient if (left < 0) != (right < 0) else quotient
            stack.append(value)
        return stack[0]
