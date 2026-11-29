from __future__ import annotations

class Solution:

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """Group lowercase words by immutable letter-frequency signatures."""
        groups: dict[tuple[int, ...], list[str]] = {}
        for word in strs:
            counts = [0] * 26
            for character in word:
                counts[ord(character) - ord('a')] += 1
            groups.setdefault(tuple(counts), []).append(word)
        return list(groups.values())
