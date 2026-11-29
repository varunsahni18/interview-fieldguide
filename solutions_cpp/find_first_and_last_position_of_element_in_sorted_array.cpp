#include <cstddef>
#include <vector>

class Solution {
  public:
    std::vector<int> searchRange(const std::vector<int>& nums, int target) {
        auto boundary = [&](bool strict) {
            std::size_t left = 0, right = nums.size();
            while (left < right) {
                const auto middle = left + (right - left) / 2;
                if (nums[middle] < target || (strict && nums[middle] == target))
                    left = middle + 1;
                else
                    right = middle;
            }
            return left;
        };
        const auto first = boundary(false);
        if (first == nums.size() || nums[first] != target)
            return {-1, -1};
        return {static_cast<int>(first), static_cast<int>(boundary(true) - 1)};
    }
};
