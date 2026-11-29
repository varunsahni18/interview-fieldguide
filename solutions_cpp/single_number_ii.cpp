#include <cstdint>
#include <vector>

class Solution {
  public:
    int singleNumber(const std::vector<int>& nums) {
        std::uint32_t ones = 0;
        std::uint32_t twos = 0;
        for (int value : nums) {
            const auto bits = static_cast<std::uint32_t>(value);
            ones = (ones ^ bits) & ~twos;
            twos = (twos ^ bits) & ~ones;
        }
        const std::int64_t signedValue = ones <= 0x7fffffffU
                                             ? static_cast<std::int64_t>(ones)
                                             : static_cast<std::int64_t>(ones) - (1LL << 32);
        return static_cast<int>(signedValue);
    }
};
