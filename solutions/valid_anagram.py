from __future__ import annotations

class Solution:

    def isAnagram(self, s: str, t: str) -> bool:
        """Check lowercase English anagrams with fixed-size frequency balances."""
        if len(s) != len(t):
            return False
        balances = [0] * 26
        for first, second in zip(s, t):
            balances[ord(first) - ord('a')] += 1
            balances[ord(second) - ord('a')] -= 1
        return all((balance == 0 for balance in balances))
