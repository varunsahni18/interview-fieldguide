from __future__ import annotations

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        """Return the shortest lowercase transformation length in words."""
        if beginWord == endWord:
            return 1
        unused = set(wordList)
        if endWord not in unused:
            return 0
        front, back = {beginWord}, {endWord}
        unused.discard(beginWord)
        unused.discard(endWord)
        length = 1
        alphabet = 'abcdefghijklmnopqrstuvwxyz'
        while front and back:
            if len(front) > len(back):
                front, back = back, front
            following = set()
            for word in front:
                for index in range(len(word)):
                    for character in alphabet:
                        if character == word[index]:
                            continue
                        candidate = word[:index]+character+word[index+1:]
                        if candidate in back:
                            return length + 1
                        if candidate in unused:
                            unused.remove(candidate)
                            following.add(candidate)
            front = following
            length += 1
        return 0
