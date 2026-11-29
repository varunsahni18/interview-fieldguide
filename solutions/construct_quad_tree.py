from __future__ import annotations

class Node:

    def __init__(self, val: bool, isLeaf: bool, topLeft: Node | None=None, topRight: Node | None=None, bottomLeft: Node | None=None, bottomRight: Node | None=None) -> None:
        self.val, self.isLeaf = (val, isLeaf)
        self.topLeft, self.topRight = (topLeft, topRight)
        self.bottomLeft, self.bottomRight = (bottomLeft, bottomRight)

class Solution:

    def construct(self, grid: list[list[int]]) -> Node:
        """Compress equal quadrants after a single pixel-level traversal."""

        def build(row: int, col: int, size: int) -> Node:
            if size == 1:
                return Node(bool(grid[row][col]), True)
            half = size // 2
            children = [build(row, col, half), build(row, col + half, half), build(row + half, col, half), build(row + half, col + half, half)]
            if all((child.isLeaf and child.val == children[0].val for child in children)):
                return Node(children[0].val, True)
            return Node(False, False, *children)
        return build(0, 0, len(grid))
