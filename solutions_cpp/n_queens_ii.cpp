#include <cstdint>
#include <functional>

class Solution {
  public:
    int totalNQueens(int n) {
        const std::uint32_t full = (std::uint32_t{1} << n) - 1;
        std::function<int(std::uint32_t, std::uint32_t, std::uint32_t)> count =
            [&](auto columns, auto left, auto right) {
                if (columns == full)
                    return 1;
                auto available = full & ~(columns | left | right);
                int result = 0;
                while (available) {
                    const auto bit = available & (~available + 1U);
                    available ^= bit;
                    result += count(columns | bit, ((left | bit) << 1) & full, (right | bit) >> 1);
                }
                return result;
            };
        return count(0U, 0U, 0U);
    }
};
