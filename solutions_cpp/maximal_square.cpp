#include <algorithm>
#include <cstddef>
#include <vector>

class Solution {
  public:
    int maximalSquare(const std::vector<std::vector<char>>& matrix) {
        if (matrix.empty() || matrix[0].empty()) {
            return 0;
        }
        const std::size_t rows = matrix.size();
        const std::size_t cols = matrix[0].size();
        const bool transpose = cols > rows;
        const auto width = std::min(rows, cols);
        const auto height = std::max(rows, cols);
        std::vector<int> sides(width + 1, 0);
        int bestSide = 0;
        for (std::size_t scanIndex = 0; scanIndex < height; ++scanIndex) {
            int diagonal = 0;
            for (std::size_t position = 1; position <= width; ++position) {
                const char value =
                    transpose ? matrix[position - 1][scanIndex] : matrix[scanIndex][position - 1];
                const int above = sides[position];
                sides[position] =
                    value == '1' ? 1 + std::min({above, sides[position - 1], diagonal}) : 0;
                bestSide = std::max(bestSide, sides[position]);
                diagonal = above;
            }
        }
        return bestSide * bestSide;
    }
};
