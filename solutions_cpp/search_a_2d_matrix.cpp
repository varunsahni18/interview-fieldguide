#include <cstddef>
#include <vector>

class Solution {
  public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        if (matrix.empty() || matrix[0].empty())
            return false;
        const auto cols = matrix[0].size(), total = matrix.size() * cols;
        std::size_t left = 0, right = total;
        while (left < right) {
            const auto middle = left + (right - left) / 2;
            if (matrix[middle / cols][middle % cols] < target)
                left = middle + 1;
            else
                right = middle;
        }
        return left < total && matrix[left / cols][left % cols] == target;
    }
};
