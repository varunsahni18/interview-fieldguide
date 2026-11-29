from __future__ import annotations

from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        """Return whether the prerequisite digraph is acyclic."""
        dependents = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, prerequisite in prerequisites:
            dependents[prerequisite].append(course)
            indegree[course] += 1
        available = deque(course for course in range(numCourses) if indegree[course] == 0)
        completed = 0
        while available:
            course = available.popleft()
            completed += 1
            for dependent in dependents[course]:
                indegree[dependent] -= 1
                if indegree[dependent] == 0:
                    available.append(dependent)
        return completed == numCourses
