from __future__ import annotations

from collections import deque

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        """Find a shortest bank-constrained sequence of single-base changes."""
        if startGene == endGene:
            return 0
        unseen = set(bank)
        if endGene not in unseen:
            return -1
        unseen.discard(startGene)
        queue = deque([(startGene,0)])
        while queue:
            gene, distance = queue.popleft()
            for index in range(len(gene)):
                for base in 'ACGT':
                    if base == gene[index]:
                        continue
                    candidate = gene[:index] + base + gene[index+1:]
                    if candidate == endGene:
                        return distance + 1
                    if candidate in unseen:
                        unseen.remove(candidate)
                        queue.append((candidate,distance+1))
        return -1
