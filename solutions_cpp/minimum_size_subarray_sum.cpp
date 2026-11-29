#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <vector>

// Positivity makes the window sum monotone when either boundary advances.
class Solution {
  public:
    int minSubArrayLen(int target, std::vector<int>& nums) {
        std::size_t left = 0, best = nums.size() + 1;
        std::int64_t sum = 0;
        for (std::size_t right = 0; right < nums.size(); ++right) {
            sum += nums[right];
            while (sum >= target) {
                best = std::min(best, right - left + 1);
                sum -= nums[left++];
            }
        }
        return best > nums.size() ? 0 : static_cast<int>(best);
    }
};
