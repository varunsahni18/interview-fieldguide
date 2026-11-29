#include <algorithm>
#include <cstddef>
#include <queue>
#include <utility>
#include <vector>

class Solution {
  public:
    int findMaximizedCapital(int k, int w, const std::vector<int>& profits,
                             const std::vector<int>& capital) {
        std::vector<std::pair<int, int>> projects;
        for (std::size_t index = 0; index < profits.size(); ++index) {
            projects.emplace_back(capital[index], profits[index]);
        }
        std::sort(projects.begin(), projects.end());
        std::priority_queue<int> available;
        std::size_t cursor = 0;
        long long wealth = w;
        for (int step = 0; step < k; ++step) {
            while (cursor < projects.size() && projects[cursor].first <= wealth) {
                available.push(projects[cursor].second);
                ++cursor;
            }
            if (available.empty()) {
                break;
            }
            wealth += available.top();
            available.pop();
        }
        return static_cast<int>(wealth); // Official answer fits a signed int.
    }
};
