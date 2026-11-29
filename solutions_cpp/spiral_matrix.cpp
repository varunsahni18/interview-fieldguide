#include <vector>

// Traverse one outer ring, then shrink the unvisited rectangle.
class Solution {
  public:
    std::vector<int> spiralOrder(std::vector<std::vector<int>>& matrix) {
        if (matrix.empty() || matrix.front().empty())
            return {};
        int top = 0, bottom = static_cast<int>(matrix.size()) - 1;
        int left = 0, right = static_cast<int>(matrix.front().size()) - 1;
        std::vector<int> values;
        values.reserve(matrix.size() * matrix.front().size());
        while (top <= bottom && left <= right) {
            for (int column = left; column <= right; ++column)
                values.push_back(matrix[top][column]);
            ++top;
            for (int row = top; row <= bottom; ++row)
                values.push_back(matrix[row][right]);
            --right;
            if (top <= bottom) {
                for (int column = right; column >= left; --column)
                    values.push_back(matrix[bottom][column]);
                --bottom;
            }
            if (left <= right) {
                for (int row = bottom; row >= top; --row)
                    values.push_back(matrix[row][left]);
                ++left;
            }
        }
        return values;
    }
};
