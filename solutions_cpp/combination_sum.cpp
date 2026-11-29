#include <algorithm>
#include <cstddef>
#include <functional>
#include <vector>

class Solution {
  public:
    std::vector<std::vector<int>> combinationSum(const std::vector<int>& candidates, int target) {
        auto values = candidates;
        std::sort(values.begin(), values.end());
        std::vector<std::vector<int>> result;
        std::vector<int> path;
        std::function<void(std::size_t, int)> visit = [&](std::size_t start, int remaining) {
            if (remaining == 0) {
                result.push_back(path);
                return;
            }
            for (std::size_t index = start; index < values.size() && values[index] <= remaining;
                 ++index) {
                path.push_back(values[index]);
                visit(index, remaining - values[index]);
                path.pop_back();
            }
        };
        visit(0, target);
        return result;
    }
};
