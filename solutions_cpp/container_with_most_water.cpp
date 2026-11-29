#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <vector>

// A shorter endpoint cannot improve if the opposite endpoint moves inward.
class Solution {
  public:
    int maxArea(std::vector<int>& height) {
        if (height.empty())
            return 0;
        std::size_t left = 0, right = height.size() - 1;
        std::int64_t best = 0;
        while (left < right) {
            best = std::max(best, static_cast<std::int64_t>(right - left) *
                                      std::min(height[left], height[right]));
            if (height[left] <= height[right])
                ++left;
            else
                --right;
        }
        return static_cast<int>(best);
    }
};
