from __future__ import annotations

class Solution:

    def isIsomorphic(self, s: str, t: str) -> bool:
        """Check a consistent one-to-one correspondence between symbols."""
        if len(s) != len(t):
            return False
        forward: dict[str, str] = {}
        backward: dict[str, str] = {}
        for source, target in zip(s, t):
            if source in forward and forward[source] != target:
                return False
            if target in backward and backward[target] != source:
                return False
            forward[source] = target
            backward[target] = source
        return True
