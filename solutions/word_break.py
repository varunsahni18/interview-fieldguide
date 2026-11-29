from __future__ import annotations

class Solution:

    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        """Test segmentation using a trie and reachable boundaries."""
        trie: dict = {}
        terminal = object()
        longest = 0
        for word in wordDict:
            node = trie
            longest = max(longest, len(word))
            for character in word:
                node = node.setdefault(character, {})
            node[terminal] = True
        reachable = [False] * (len(s) + 1)
        reachable[0] = True
        for start in range(len(s)):
            if not reachable[start]:
                continue
            node = trie
            for end in range(start, min(len(s), start + longest)):
                if s[end] not in node:
                    break
                node = node[s[end]]
                if terminal in node:
                    reachable[end + 1] = True
            if reachable[-1]:
                return True
        return reachable[-1]
