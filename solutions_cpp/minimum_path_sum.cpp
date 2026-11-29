#include <algorithm>
#include <cstddef>
#include <limits>
#include <vector>

class Solution {
  public:
    int minPathSum(const std::vector<std::vector<int>>& grid) {
        const std::size_t rows = grid.size();
        const std::size_t cols = grid[0].size();
        const bool transpose = cols > rows;
        const auto width = std::min(rows, cols);
        const auto height = std::max(rows, cols);
        const long long infinity = std::numeric_limits<long long>::max() / 4;
        std::vector<long long> costs(width, infinity);
        costs[0] = 0;
        for (std::size_t scanIndex = 0; scanIndex < height; ++scanIndex) {
            for (std::size_t position = 0; position < width; ++position) {
                const int value = transpose ? grid[position][scanIndex] : grid[scanIndex][position];
                const auto left = position > 0 ? costs[position - 1] : infinity;
                costs[position] = value + std::min(costs[position], left);
            }
        }
        return static_cast<int>(costs.back());
    }
};
