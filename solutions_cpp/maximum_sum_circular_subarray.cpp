#include <algorithm>
#include <cstddef>
#include <vector>

class Solution {
  public:
    int maxSubarraySumCircular(const std::vector<int>& nums) {
        long long max_ending = nums.front(), min_ending = nums.front(), maximum = nums.front(),
                  minimum = nums.front(), total = nums.front();
        for (std::size_t index = 1; index < nums.size(); ++index) {
            const long long value = nums[index];
            max_ending = std::max(value, max_ending + value);
            min_ending = std::min(value, min_ending + value);
            maximum = std::max(maximum, max_ending);
            minimum = std::min(minimum, min_ending);
            total += value;
        }
        return static_cast<int>(maximum < 0 ? maximum : std::max(maximum, total - minimum));
    }
};
