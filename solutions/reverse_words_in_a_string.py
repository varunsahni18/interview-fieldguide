from __future__ import annotations

class Solution:

    def reverseWords(self, s: str) -> str:
        """Reverse word order and normalize separating whitespace."""
        words = s.split()
        return ' '.join(reversed(words))
