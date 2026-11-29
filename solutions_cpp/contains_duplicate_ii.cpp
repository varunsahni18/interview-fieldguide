#include <cstddef>
#include <unordered_set>
#include <vector>

// Only the preceding k values can form a qualifying duplicate with the current value.
class Solution {
  public:
    bool containsNearbyDuplicate(std::vector<int>& nums, int k) {
        if (k <= 0)
            return false;
        std::unordered_set<int> recent_values;
        for (std::size_t index = 0; index < nums.size(); ++index) {
            if (recent_values.count(nums[index]))
                return true;
            recent_values.insert(nums[index]);
            if (index >= static_cast<std::size_t>(k))
                recent_values.erase(nums[index - k]);
        }
        return false;
    }
};
