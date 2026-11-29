#include <cstddef>
#include <functional>
#include <utility>
#include <vector>

class Solution {
  public:
    std::vector<std::vector<int>> permute(const std::vector<int>& nums) {
        auto values = nums;
        std::vector<std::vector<int>> result;
        std::function<void(std::size_t)> visit = [&](std::size_t position) {
            if (position == values.size()) {
                result.push_back(values);
                return;
            }
            for (std::size_t candidate = position; candidate < values.size(); ++candidate) {
                std::swap(values[position], values[candidate]);
                visit(position + 1);
                std::swap(values[position], values[candidate]);
            }
        };
        visit(0);
        return result;
    }
};
