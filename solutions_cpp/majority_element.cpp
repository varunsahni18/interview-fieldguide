#include <vector>

// Cancel unlike pairs; a strict majority cannot be completely cancelled.
class Solution {
  public:
    int majorityElement(std::vector<int>& nums) {
        int candidate = 0, balance = 0;
        for (int value : nums) {
            if (balance == 0)
                candidate = value;
            balance += value == candidate ? 1 : -1;
        }
        return candidate;
    }
};
