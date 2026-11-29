from __future__ import annotations

class RatioUnionFind:
    """Disjoint sets storing positive multiplicative node/parent ratios."""
    def __init__(self) -> None:
        self.parent: dict[str, str] = {}
        self.weight: dict[str, float] = {}
        self.size: dict[str, int] = {}

    def find(self, item: str) -> tuple[str, float]:
        path = []
        root = item
        while self.parent[root] != root:
            path.append(root)
            root = self.parent[root]
        ratio = 1.0
        for node in reversed(path):
            ratio *= self.weight[node]
            self.parent[node] = root
            self.weight[node] = ratio
        return root, self.weight[item]

    def add_equation(self, left: str, right: str, value: float) -> None:
        for item in (left, right):
            if item not in self.parent:
                self.parent[item], self.weight[item], self.size[item] = item, 1.0, 1
        left_root, left_ratio = self.find(left)
        right_root, right_ratio = self.find(right)
        if left_root == right_root:
            return
        if self.size[left_root] < self.size[right_root]:
            self.parent[left_root] = right_root
            self.weight[left_root] = value * right_ratio / left_ratio
            self.size[right_root] += self.size[left_root]
        else:
            self.parent[right_root] = left_root
            self.weight[right_root] = left_ratio / (value * right_ratio)
            self.size[left_root] += self.size[right_root]

    def ratio(self, left: str, right: str) -> float:
        if left not in self.parent or right not in self.parent:
            return -1.0
        left_root, left_ratio = self.find(left)
        right_root, right_ratio = self.find(right)
        return left_ratio / right_ratio if left_root == right_root else -1.0

class Solution:
    def calcEquation(self, equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:
        """Answer consistent positive division equations with weighted sets."""
        ratios = RatioUnionFind()
        for (left, right), value in zip(equations, values):
            ratios.add_equation(left, right, value)
        return [ratios.ratio(left, right) for left, right in queries]
