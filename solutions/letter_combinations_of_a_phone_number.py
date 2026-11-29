from __future__ import annotations

class Solution:

    def letterCombinations(self, digits: str) -> list[str]:
        """Return the keypad Cartesian product for digits 2 through 9."""
        if not digits:
            return []
        keypad = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
        prefixes = ['']
        for digit in digits:
            prefixes = [prefix + letter for prefix in prefixes for letter in keypad[digit]]
        return prefixes
