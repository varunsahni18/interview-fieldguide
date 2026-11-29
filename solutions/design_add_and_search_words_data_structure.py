from __future__ import annotations

class _WordNode:
    def __init__(self) -> None:
        self.children: dict[str, _WordNode] = {}
        self.terminal = False

class WordDictionary:
    """A trie dictionary with single-character dot wildcard searches."""
    def __init__(self) -> None:
        self._root = _WordNode()

    def addWord(self, word: str) -> None:
        node = self._root
        for character in word:
            if character not in node.children:
                node.children[character] = _WordNode()
            node = node.children[character]
        node.terminal = True

    def search(self, word: str) -> bool:
        frontier = [self._root]
        for character in word:
            following = []
            for node in frontier:
                if character == '.':
                    following.extend(node.children.values())
                elif character in node.children:
                    following.append(node.children[character])
            frontier = following
            if not frontier:
                return False
        return any(node.terminal for node in frontier)
