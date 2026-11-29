from __future__ import annotations

class Solution:

    def lengthOfLongestSubstring(self, s: str) -> int:
        """Return the longest duplicate-free substring length."""
        last_seen: dict[str, int] = {}
        left = best_length = 0
        for right, character in enumerate(s):
            if character in last_seen:
                left = max(left, last_seen[character] + 1)
            last_seen[character] = right
            best_length = max(best_length, right - left + 1)
        return best_length
