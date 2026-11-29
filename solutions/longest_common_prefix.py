from __future__ import annotations

class Solution:

    def longestCommonPrefix(self, strs: list[str]) -> str:
        """Return the longest prefix shared by every supplied string."""
        if not strs:
            return ''
        for index, character in enumerate(strs[0]):
            for string_index in range(1, len(strs)):
                text = strs[string_index]
                if index >= len(text) or text[index] != character:
                    return strs[0][:index]
        return strs[0]
