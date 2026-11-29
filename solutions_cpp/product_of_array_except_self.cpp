#include <cstddef>
#include <cstdint>
#include <vector>

// Separate the excluded position from products on its left and right.
class Solution {
  public:
    std::vector<int> productExceptSelf(std::vector<int>& nums) {
        std::vector<int> products(nums.size(), 1);
        std::int64_t prefix = 1, suffix = 1;
        for (std::size_t index = 0; index < nums.size(); ++index) {
            products[index] = static_cast<int>(prefix);
            prefix *= nums[index];
        }
        for (std::size_t end = nums.size(); end > 0; --end) {
            const auto index = end - 1;
            products[index] = static_cast<int>(products[index] * suffix);
            suffix *= nums[index];
        }
        return products;
    }
};
