#include <algorithm>
#include <cstddef>
#include <limits>
#include <vector>

class Solution {
  public:
    int maxProfit(int k, const std::vector<int>& prices) {
        if (k >= static_cast<int>(prices.size() / 2)) {
            int profit = 0;
            for (std::size_t index = 1; index < prices.size(); ++index) {
                profit += std::max(0, prices[index] - prices[index - 1]);
            }
            return profit;
        }
        std::vector<int> cash(static_cast<std::size_t>(k) + 1, 0);
        std::vector<int> hold(cash.size(), std::numeric_limits<int>::min() / 2);
        for (int price : prices) {
            for (int transaction = k; transaction > 0; --transaction) {
                cash[transaction] = std::max(cash[transaction], hold[transaction] + price);
                hold[transaction] = std::max(hold[transaction], cash[transaction - 1] - price);
            }
        }
        return cash[k];
    }
};
