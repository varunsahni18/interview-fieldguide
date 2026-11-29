from __future__ import annotations

class Solution:

    def hIndex(self, citations: list[int]) -> int:
        """Compute h-index with citation counts capped at paper count."""
        paper_count = len(citations)
        frequencies = [0] * (paper_count + 1)
        for citation_count in citations:
            frequencies[min(citation_count, paper_count)] += 1
        eligible = 0
        for threshold in range(paper_count, -1, -1):
            eligible += frequencies[threshold]
            if eligible >= threshold:
                return threshold
        return 0
