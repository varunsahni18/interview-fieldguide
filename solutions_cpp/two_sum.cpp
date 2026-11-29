#include <unordered_map>
#include <vector>

// Look for the missing partner among earlier values before inserting the current index.
class Solution {
  public:
    std::vector<int> twoSum(std::vector<int>& nums, int target) {
        std::unordered_map<long long, int> earlier_indices;
        for (int index = 0; index < static_cast<int>(nums.size()); ++index) {
            long long complement = static_cast<long long>(target) - nums[index];
            auto partner = earlier_indices.find(complement);
            if (partner != earlier_indices.end())
                return {partner->second, index};
            earlier_indices[nums[index]] = index;
        }
        return {};
    }
};
