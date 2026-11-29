from __future__ import annotations

class Node:
    """Graph node; equal labels do not merge distinct identities."""
    def __init__(self, val: int = 0, neighbors: list[Node] | None = None) -> None:
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: Node | None) -> Node | None:
        """Clone the entire reachable adjacency structure iteratively."""
        if node is None:
            return None
        clones = {node: Node(node.val)}
        pending = [node]
        while pending:
            original = pending.pop()
            for neighbor in original.neighbors:
                if neighbor not in clones:
                    clones[neighbor] = Node(neighbor.val)
                    pending.append(neighbor)
                clones[original].neighbors.append(clones[neighbor])
        return clones[node]
