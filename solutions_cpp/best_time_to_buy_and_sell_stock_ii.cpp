#include <algorithm>
#include <cstddef>
#include <vector>

// Unlimited transactions let every rising edge contribute independently.
class Solution {
  public:
    int maxProfit(std::vector<int>& prices) {
        int profit = 0;
        for (std::size_t day = 1; day < prices.size(); ++day)
            profit += std::max(0, prices[day] - prices[day - 1]);
        return profit;
    }
};
