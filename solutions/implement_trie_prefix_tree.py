from __future__ import annotations

class _TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.terminal = False

class Trie:
    """A mutable character trie supporting exact and prefix membership."""
    def __init__(self) -> None:
        self._root = _TrieNode()

    def insert(self, word: str) -> None:
        node = self._root
        for character in word:
            if character not in node.children:
                node.children[character] = _TrieNode()
            node = node.children[character]
        node.terminal = True

    def _walk(self, text: str) -> _TrieNode | None:
        node = self._root
        for character in text:
            node = node.children.get(character)
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.terminal

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
