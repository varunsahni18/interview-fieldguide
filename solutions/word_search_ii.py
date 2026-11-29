from __future__ import annotations

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        """Find distinct dictionary words, restoring the temporarily marked board."""
        if not board or not board[0]:
            return []
        trie: dict = {}
        for word in words:
            node = trie
            for character in word:
                node = node.setdefault(character, {})
            node['#'] = word
        rows, columns = len(board), len(board[0])
        found = []
        def search(row: int, column: int, parent: dict) -> None:
            character = board[row][column]
            node = parent.get(character)
            if node is None:
                return
            word = node.pop('#', None)
            if word is not None:
                found.append(word)
            board[row][column] = '#'
            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr,nc = row+dr,column+dc
                if 0 <= nr < rows and 0 <= nc < columns and board[nr][nc] in node:
                    search(nr,nc,node)
            board[row][column] = character
            if not node:
                del parent[character]
        for row in range(rows):
            for column in range(columns):
                if board[row][column] in trie:
                    search(row,column,trie)
        return found
