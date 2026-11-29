from __future__ import annotations

class Solution:

    def wordPattern(self, pattern: str, s: str) -> bool:
        """Check a bijection between pattern symbols and space-delimited words."""
        words = s.split()
        if len(pattern) != len(words):
            return False
        symbol_to_word: dict[str, str] = {}
        word_to_symbol: dict[str, str] = {}
        for symbol, word in zip(pattern, words):
            if symbol in symbol_to_word and symbol_to_word[symbol] != word:
                return False
            if word in word_to_symbol and word_to_symbol[word] != symbol:
                return False
            symbol_to_word[symbol] = word
            word_to_symbol[word] = symbol
        return True
