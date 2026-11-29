#include <algorithm>
#include <utility>
#include <vector>

// Clockwise rotation maps (row,column) to (column,n-1-row).
class Solution {
  public:
    void rotate(std::vector<std::vector<int>>& matrix) {
        const int side = static_cast<int>(matrix.size());
        for (int row = 0; row < side; ++row)
            for (int column = row + 1; column < side; ++column)
                std::swap(matrix[row][column], matrix[column][row]);
        for (auto& row : matrix)
            std::reverse(row.begin(), row.end());
    }
};
