#include <algorithm>
#include <vector>

class Solution {
  public:
    int lengthOfLIS(const std::vector<int>& nums) {
        std::vector<int> tails;
        for (int value : nums) {
            auto position = std::lower_bound(tails.begin(), tails.end(), value);
            if (position == tails.end()) {
                tails.push_back(value);
            } else {
                *position = value;
            }
        }
        return static_cast<int>(tails.size());
    }
};
