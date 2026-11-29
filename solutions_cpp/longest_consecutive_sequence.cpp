#include <algorithm>
#include <unordered_set>
#include <vector>

// Expand a run only at a value that has no predecessor.
class Solution {
  public:
    int longestConsecutive(std::vector<int>& nums) {
        std::unordered_set<long long> values(nums.begin(), nums.end());
        int longest = 0;
        for (long long start : values) {
            if (values.count(start - 1))
                continue;
            long long following = start + 1;
            while (values.count(following))
                ++following;
            longest = std::max(longest, static_cast<int>(following - start));
        }
        return longest;
    }
};
