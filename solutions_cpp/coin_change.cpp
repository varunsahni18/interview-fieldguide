#include <algorithm>
#include <cstddef>
#include <vector>

class Solution {
  public:
    int coinChange(const std::vector<int>& coins, int amount) {
        std::vector<int> best(static_cast<std::size_t>(amount) + 1, amount + 1);
        best[0] = 0;
        for (int subtotal = 1; subtotal <= amount; ++subtotal) {
            for (int coin : coins) {
                if (coin <= subtotal) {
                    best[subtotal] = std::min(best[subtotal], best[subtotal - coin] + 1);
                }
            }
        }
        return best[amount] > amount ? -1 : best[amount];
    }
};
