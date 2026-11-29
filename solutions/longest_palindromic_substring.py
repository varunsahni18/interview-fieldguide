from __future__ import annotations

class Solution:

    def longestPalindrome(self, s: str) -> str:
        """Find a longest palindrome with linear-time odd/even Manacher scans."""
        size = len(s)
        if size == 0:
            return ''
        best_start, best_length = (0, 1)
        odd = [0] * size
        left, right = (0, -1)
        for center in range(size):
            radius = 1 if center > right else min(odd[left + right - center], right - center + 1)
            while center - radius >= 0 and center + radius < size and (s[center - radius] == s[center + radius]):
                radius += 1
            odd[center] = radius
            length = 2 * radius - 1
            if length > best_length:
                best_start, best_length = (center - radius + 1, length)
            if center + radius - 1 > right:
                left, right = (center - radius + 1, center + radius - 1)
        even = [0] * size
        left, right = (0, -1)
        for center in range(size):
            radius = 0 if center > right else min(even[left + right - center + 1], right - center + 1)
            while center - radius - 1 >= 0 and center + radius < size and (s[center - radius - 1] == s[center + radius]):
                radius += 1
            even[center] = radius
            length = 2 * radius
            if length > best_length:
                best_start, best_length = (center - radius, length)
            if center + radius - 1 > right:
                left, right = (center - radius, center + radius - 1)
        return s[best_start:best_start + best_length]
