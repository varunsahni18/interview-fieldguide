from __future__ import annotations

class Solution:

    def lengthOfLastWord(self, s: str) -> int:
        """Measure the final ASCII-space-delimited word without allocation."""
        index = len(s) - 1
        while index >= 0 and s[index] == ' ':
            index -= 1
        end_index = index
        while index >= 0 and s[index] != ' ':
            index -= 1
        return end_index - index
