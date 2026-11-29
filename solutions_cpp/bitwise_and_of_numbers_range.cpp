#include <cstdint>

class Solution {
  public:
    int rangeBitwiseAnd(int left, int right) {
        int shifts = 0;
        while (left != right) {
            left >>= 1;
            right >>= 1;
            ++shifts;
        }
        return static_cast<int>(static_cast<std::uint32_t>(left) << shifts);
    }
};
