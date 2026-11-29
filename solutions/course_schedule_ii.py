from __future__ import annotations

from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        """Return one legal course order, or an empty list for a cycle."""
        edges = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, prerequisite in prerequisites:
            edges[prerequisite].append(course)
            indegree[course] += 1
        available = deque(i for i in range(numCourses) if indegree[i] == 0)
        order = []
        while available:
            course = available.popleft()
            order.append(course)
            for dependent in edges[course]:
                indegree[dependent] -= 1
                if indegree[dependent] == 0:
                    available.append(dependent)
        return order if len(order) == numCourses else []
