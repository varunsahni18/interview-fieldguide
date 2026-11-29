#include <algorithm>
#include <vector>

class Solution {
  public:
    int rob(const std::vector<int>& nums) {
        int before = 0;
        int current = 0;
        for (int value : nums) {
            const int next = std::max(current, before + value);
            before = current;
            current = next;
        }
        return current;
    }
};
