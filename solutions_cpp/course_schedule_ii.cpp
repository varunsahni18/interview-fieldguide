// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
#include <queue>
#include <utility>
#include <vector>

std::pair<std::vector<std::vector<int>>, std::vector<int>>
course_graph(int count, const std::vector<std::vector<int>>& prerequisites) {
    std::vector<std::vector<int>> outgoing(count);
    std::vector<int> indegree(count, 0);
    for (const auto& edge : prerequisites) {
        outgoing[edge[1]].push_back(edge[0]);
        ++indegree[edge[0]];
    }
    return {std::move(outgoing), std::move(indegree)};
}
class Solution {
  public:
    std::vector<int> findOrder(int numCourses, std::vector<std::vector<int>>& prerequisites) {
        auto [outgoing, indegree] = course_graph(numCourses, prerequisites);
        std::queue<int> ready;
        for (int course = 0; course < numCourses; ++course)
            if (indegree[course] == 0)
                ready.push(course);
        std::vector<int> order;
        while (!ready.empty()) {
            int course = ready.front();
            ready.pop();
            order.push_back(course);
            for (int next : outgoing[course])
                if (--indegree[next] == 0)
                    ready.push(next);
        }
        if (order.size() != static_cast<std::size_t>(numCourses))
            return {};
        return order;
    }
};
