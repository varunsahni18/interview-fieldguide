from __future__ import annotations
from collections import Counter

class Solution:

    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        """Return aligned windows matching the exact required word multiset."""
        if not words or not words[0]:
            return []
        word_width = len(words[0])
        required = Counter(words)
        word_count = len(words)
        answers: list[int] = []
        if word_count * word_width > len(s):
            return answers
        for offset in range(word_width):
            left = offset
            used = 0
            counts: dict[str, int] = {}
            for right in range(offset, len(s) - word_width + 1, word_width):
                token = s[right:right + word_width]
                if token not in required:
                    counts.clear()
                    used = 0
                    left = right + word_width
                    continue
                counts[token] = counts.get(token, 0) + 1
                used += 1
                while counts[token] > required[token]:
                    outgoing = s[left:left + word_width]
                    counts[outgoing] -= 1
                    left += word_width
                    used -= 1
                if used == word_count:
                    answers.append(left)
        return answers
