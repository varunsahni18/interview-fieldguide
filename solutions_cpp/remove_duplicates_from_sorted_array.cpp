#include <cstddef>
#include <vector>

// Sorted adjacency turns duplicate detection into a constant-space comparison.
class Solution {
  public:
    int removeDuplicates(std::vector<int>& nums) {
        std::size_t destination = 0;
        for (int value : nums) {
            if (destination == 0 || value != nums[destination - 1])
                nums[destination++] = value;
        }
        return static_cast<int>(destination);
    }
};
