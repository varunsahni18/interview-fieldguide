#include <cstddef>
#include <vector>

class Solution {
  public:
    int findPeakElement(const std::vector<int>& nums) {
        std::size_t left = 0, right = nums.size() - 1;
        while (left < right) {
            const auto middle = left + (right - left) / 2;
            if (nums[middle] < nums[middle + 1])
                left = middle + 1;
            else
                right = middle;
        }
        return static_cast<int>(left);
    }
};
