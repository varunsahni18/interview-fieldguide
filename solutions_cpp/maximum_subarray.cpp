#include <algorithm>
#include <cstddef>
#include <vector>

class Solution {
  public:
    int maxSubArray(const std::vector<int>& nums) {
        long long ending = nums.front(), best = ending;
        for (std::size_t index = 1; index < nums.size(); ++index) {
            ending = std::max<long long>(nums[index], ending + nums[index]);
            best = std::max(best, ending);
        }
        return static_cast<int>(best);
    }
};
