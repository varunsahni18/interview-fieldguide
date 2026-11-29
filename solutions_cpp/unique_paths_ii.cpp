#include <algorithm>
#include <cstddef>
#include <limits>
#include <vector>

class Solution {
  public:
    int uniquePathsWithObstacles(const std::vector<std::vector<int>>& obstacleGrid) {
        const std::size_t rows = obstacleGrid.size();
        const std::size_t cols = obstacleGrid[0].size();
        const bool transpose = cols > rows;
        const auto width = std::min(rows, cols);
        const auto height = std::max(rows, cols);
        const long long cap = std::numeric_limits<int>::max();
        std::vector<long long> ways(width, 0);
        ways[0] = 1;
        for (std::size_t scanIndex = 0; scanIndex < height; ++scanIndex) {
            for (std::size_t position = 0; position < width; ++position) {
                const int blocked = transpose ? obstacleGrid[position][scanIndex]
                                              : obstacleGrid[scanIndex][position];
                if (blocked != 0) {
                    ways[position] = 0;
                } else if (position > 0) {
                    ways[position] = std::min(cap, ways[position] + ways[position - 1]);
                }
            }
        }
        return static_cast<int>(ways.back());
    }
};
