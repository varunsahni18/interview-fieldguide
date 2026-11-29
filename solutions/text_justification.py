from __future__ import annotations

class Solution:

    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        """Greedily pack words and fully justify each nonfinal line."""
        lines: list[str] = []
        start = 0
        while start < len(words):
            end = start
            letters = 0
            while end < len(words) and letters + len(words[end]) + (end - start) <= maxWidth:
                letters += len(words[end])
                end += 1
            word_count = end - start
            if word_count == 1 or end == len(words):
                line = ' '.join(words[start:end]).ljust(maxWidth)
            else:
                base_spaces, extra_spaces = divmod(maxWidth - letters, word_count - 1)
                pieces: list[str] = []
                for offset in range(word_count - 1):
                    pieces.append(words[start + offset])
                    pieces.append(' ' * (base_spaces + (offset < extra_spaces)))
                pieces.append(words[end - 1])
                line = ''.join(pieces)
            lines.append(line)
            start = end
        return lines
