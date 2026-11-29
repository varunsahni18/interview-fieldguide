#include <cstddef>
#include <string>
#include <vector>

// Sorted unique values can be summarized by detecting where adjacent differences stop being one.
class Solution {
  public:
    std::vector<std::string> summaryRanges(std::vector<int>& nums) {
        std::vector<std::string> ranges;
        std::size_t index = 0;
        while (index < nums.size()) {
            int start = nums[index];
            while (index + 1 < nums.size() && static_cast<long long>(nums[index + 1]) ==
                                                  static_cast<long long>(nums[index]) + 1)
                ++index;
            int end = nums[index];
            ranges.push_back(start == end ? std::to_string(start)
                                          : std::to_string(start) + "->" + std::to_string(end));
            ++index;
        }
        return ranges;
    }
};
