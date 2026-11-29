from __future__ import annotations

class Solution:
    def calculate(self, s: str) -> int:
        """Evaluate valid +, -, parentheses and whitespace without eval."""
        result = number = 0
        sign = 1
        contexts: list[tuple[int, int]] = []
        for character in s:
            if character.isdigit():
                number = number * 10 + int(character)
            elif character in '+-':
                result += sign * number
                number = 0
                sign = 1 if character == '+' else -1
            elif character == '(':
                contexts.append((result, sign))
                result = number = 0
                sign = 1
            elif character == ')':
                result += sign * number
                outer_result, outer_sign = contexts.pop()
                result = outer_result + outer_sign * result
                number = 0
                sign = 1
        return result + sign * number
