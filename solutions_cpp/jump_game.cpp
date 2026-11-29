#include <algorithm>
#include <cstddef>
#include <vector>

// All reachable forward positions form a prefix, so only its furthest boundary matters.
class Solution {
  public:
    bool canJump(std::vector<int>& nums) {
        if (nums.empty())
            return false;
        std::size_t furthest = 0;
        for (std::size_t index = 0; index < nums.size(); ++index) {
            if (index > furthest)
                return false;
            const auto reach =
                std::min(static_cast<std::size_t>(nums[index]), nums.size() - 1 - index);
            furthest = std::max(furthest, index + reach);
            if (furthest == nums.size() - 1)
                return true;
        }
        return false;
    }
};
