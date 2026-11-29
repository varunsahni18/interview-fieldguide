#include <cstddef>
#include <vector>

// Compare against the value two retained positions back to cap each run at two.
class Solution {
  public:
    int removeDuplicates(std::vector<int>& nums) {
        std::size_t destination = 0;
        for (int value : nums)
            if (destination < 2 || value != nums[destination - 2])
                nums[destination++] = value;
        return static_cast<int>(destination);
    }
};
