#include <cstddef>
#include <vector>

class Solution {
  public:
    int searchInsert(const std::vector<int>& nums, int target) {
        std::size_t left = 0, right = nums.size();
        while (left < right) {
            const auto middle = left + (right - left) / 2;
            if (nums[middle] < target)
                left = middle + 1;
            else
                right = middle;
        }
        return static_cast<int>(left);
    }
};
