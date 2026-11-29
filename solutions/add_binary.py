from __future__ import annotations

class Solution:

    def addBinary(self, a: str, b: str) -> str:
        """Add nonempty binary strings without whole-number conversion."""
        first, second = (len(a) - 1, len(b) - 1)
        carry = 0
        bits: list[str] = []
        while first >= 0 or second >= 0 or carry:
            total = carry
            if first >= 0:
                total += ord(a[first]) - ord('0')
                first -= 1
            if second >= 0:
                total += ord(b[second]) - ord('0')
                second -= 1
            bits.append(str(total & 1))
            carry = total >> 1
        return ''.join(reversed(bits))
