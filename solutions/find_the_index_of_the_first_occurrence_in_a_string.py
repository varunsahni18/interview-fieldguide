from __future__ import annotations

class Solution:

    def strStr(self, haystack: str, needle: str) -> int:
        """Return the earliest occurrence using deterministic linear-time KMP."""
        if not needle:
            return 0
        longest_prefix = [0] * len(needle)
        matched = 0
        for index in range(1, len(needle)):
            while matched and needle[index] != needle[matched]:
                matched = longest_prefix[matched - 1]
            if needle[index] == needle[matched]:
                matched += 1
            longest_prefix[index] = matched
        matched = 0
        for index, character in enumerate(haystack):
            while matched and character != needle[matched]:
                matched = longest_prefix[matched - 1]
            if character == needle[matched]:
                matched += 1
            if matched == len(needle):
                return index - len(needle) + 1
        return -1
