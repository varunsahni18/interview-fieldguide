#include <algorithm>
#include <cstddef>
#include <vector>

// Count jumps by finishing one reachable interval at a time.
class Solution {
  public:
    int jump(std::vector<int>& nums) {
        if (nums.empty())
            return -1;
        std::size_t boundary = 0, furthest = 0;
        int jumps = 0;
        for (std::size_t index = 0; index + 1 < nums.size(); ++index) {
            if (index > furthest)
                return -1;
            furthest = std::max(furthest, index + std::min(static_cast<std::size_t>(nums[index]),
                                                           nums.size() - 1 - index));
            if (index == boundary) {
                if (furthest == boundary)
                    return -1;
                ++jumps;
                boundary = furthest;
                if (boundary == nums.size() - 1)
                    return jumps;
            }
        }
        return jumps;
    }
};
