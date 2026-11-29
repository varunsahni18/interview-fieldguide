from __future__ import annotations

class Solution:

    def intToRoman(self, num: int) -> str:
        """Encode an integer from 1 through 3999 in canonical Roman form."""
        if not 1 <= num <= 3999:
            raise ValueError('num must be in 1..3999')
        tokens = ((1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I'))
        parts: list[str] = []
        for value, token in tokens:
            repetitions, num = divmod(num, value)
            parts.append(token * repetitions)
        return ''.join(parts)
