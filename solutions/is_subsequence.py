from __future__ import annotations

class Solution:

    def isSubsequence(self, s: str, t: str) -> bool:
        """Greedily match s inside t while preserving character order."""
        next_needed = 0
        for character in t:
            if next_needed < len(s) and character == s[next_needed]:
                next_needed += 1
        return next_needed == len(s)
