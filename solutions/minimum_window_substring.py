from __future__ import annotations
from collections import Counter

class Solution:

    def minWindow(self, s: str, t: str) -> str:
        """Return the shortest substring covering target multiplicities."""
        if not t or len(t) > len(s):
            return ''
        remaining = Counter(t)
        missing = len(t)
        left = best_start = 0
        best_length = len(s) + 1
        for right, character in enumerate(s):
            if remaining[character] > 0:
                missing -= 1
            remaining[character] -= 1
            while missing == 0:
                length = right - left + 1
                if length < best_length:
                    best_start, best_length = (left, length)
                outgoing = s[left]
                remaining[outgoing] += 1
                if remaining[outgoing] > 0:
                    missing += 1
                left += 1
        return '' if best_length > len(s) else s[best_start:best_start + best_length]
