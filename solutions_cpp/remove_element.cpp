#include <cstddef>
#include <vector>

// Separate reading from writing to compact retained values in place.
class Solution {
  public:
    int removeElement(std::vector<int>& nums, int val) {
        std::size_t destination = 0;
        for (int value : nums)
            if (value != val)
                nums[destination++] = value;
        return static_cast<int>(destination);
    }
};
