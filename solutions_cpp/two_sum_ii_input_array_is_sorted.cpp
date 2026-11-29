#include <cstddef>
#include <cstdint>
#include <vector>

// Sorted order proves which endpoint cannot participate in a solution.
class Solution {
  public:
    std::vector<int> twoSum(std::vector<int>& numbers, int target) {
        if (numbers.empty())
            return {};
        std::size_t left = 0, right = numbers.size() - 1;
        while (left < right) {
            const auto total = static_cast<std::int64_t>(numbers[left]) + numbers[right];
            if (total == target)
                return {static_cast<int>(left + 1), static_cast<int>(right + 1)};
            if (total < target)
                ++left;
            else
                --right;
        }
        return {};
    }
};
