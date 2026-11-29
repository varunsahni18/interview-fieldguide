#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <vector>

// Express a rotation as reversal of the whole sequence and its two blocks.
class Solution {
  public:
    void rotate(std::vector<int>& nums, int k) {
        if (nums.empty())
            return;
        std::int64_t size = static_cast<std::int64_t>(nums.size());
        std::int64_t shift = (static_cast<std::int64_t>(k) % size + size) % size;
        if (shift == 0)
            return;
        std::reverse(nums.begin(), nums.end());
        auto boundary = nums.begin() + static_cast<std::ptrdiff_t>(shift);
        std::reverse(nums.begin(), boundary);
        std::reverse(boundary, nums.end());
    }
};
