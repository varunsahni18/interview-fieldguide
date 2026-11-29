#include <algorithm>
#include <vector>

class Solution {
  public:
    int minimumTotal(const std::vector<std::vector<int>>& triangle) {
        std::vector<int> costs = triangle.back();
        for (int row = static_cast<int>(triangle.size()) - 2; row >= 0; --row) {
            for (int col = 0; col <= row; ++col) {
                costs[col] = triangle[row][col] + std::min(costs[col], costs[col + 1]);
            }
        }
        return costs[0];
    }
};
