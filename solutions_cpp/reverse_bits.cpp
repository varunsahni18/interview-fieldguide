#include <cstdint>

class Solution {
  public:
    std::uint32_t reverseBits(std::uint32_t n) {
        std::uint32_t result = 0;
        for (int bit = 0; bit < 32; ++bit) {
            result = (result << 1) | (n & 1U);
            n >>= 1;
        }
        return result;
    }
};
