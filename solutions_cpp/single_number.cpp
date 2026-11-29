#include <vector>

class Solution {
  public:
    int singleNumber(const std::vector<int>& nums) {
        int unique = 0;
        for (int value : nums) {
            unique ^= value;
        }
        return unique;
    }
};
