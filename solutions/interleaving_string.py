from __future__ import annotations

class Solution:

    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        """Test ordered interleaving using the shorter source as DP width."""
        if len(s1) + len(s2) != len(s3):
            return False
        if len(s2) > len(s1):
            s1, s2 = (s2, s1)
        possible = [False] * (len(s2) + 1)
        possible[0] = True
        for col in range(1, len(s2) + 1):
            possible[col] = possible[col - 1] and s2[col - 1] == s3[col - 1]
        for row in range(1, len(s1) + 1):
            possible[0] = possible[0] and s1[row - 1] == s3[row - 1]
            for col in range(1, len(s2) + 1):
                target = s3[row + col - 1]
                possible[col] = possible[col] and s1[row - 1] == target or (possible[col - 1] and s2[col - 1] == target)
        return possible[-1]
