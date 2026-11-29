from __future__ import annotations

class Solution:

    def candy(self, ratings: list[int]) -> int:
        """Return the minimum candy total by accounting for monotone slopes."""
        if not ratings:
            return 0
        total = 1
        rising = falling = peak = 0
        for index in range(1, len(ratings)):
            if ratings[index] > ratings[index - 1]:
                rising += 1
                peak = rising
                falling = 0
                total += rising + 1
            elif ratings[index] == ratings[index - 1]:
                rising = falling = peak = 0
                total += 1
            else:
                rising = 0
                falling += 1
                total += falling + 1
                if peak >= falling:
                    total -= 1
        return total
