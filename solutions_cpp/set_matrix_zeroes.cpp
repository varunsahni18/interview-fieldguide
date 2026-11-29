#include <algorithm>
#include <cstddef>
#include <vector>

// Use existing boundary cells to remember which rows and columns must be zeroed.
class Solution {
  public:
    void setZeroes(std::vector<std::vector<int>>& matrix) {
        if (matrix.empty() || matrix.front().empty())
            return;
        bool first_row_zero = false, first_column_zero = false;
        for (int value : matrix.front())
            first_row_zero = first_row_zero || value == 0;
        for (const auto& row : matrix)
            first_column_zero = first_column_zero || row.front() == 0;
        for (std::size_t row = 1; row < matrix.size(); ++row)
            for (std::size_t column = 1; column < matrix.front().size(); ++column) {
                if (matrix[row][column] == 0) {
                    matrix[row][0] = 0;
                    matrix[0][column] = 0;
                }
            }
        for (std::size_t row = 1; row < matrix.size(); ++row)
            for (std::size_t column = 1; column < matrix.front().size(); ++column) {
                if (matrix[row][0] == 0 || matrix[0][column] == 0)
                    matrix[row][column] = 0;
            }
        if (first_row_zero)
            std::fill(matrix.front().begin(), matrix.front().end(), 0);
        if (first_column_zero)
            for (auto& row : matrix)
                row.front() = 0;
    }
};
