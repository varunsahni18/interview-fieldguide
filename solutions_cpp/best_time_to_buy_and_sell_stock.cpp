#include <algorithm>
#include <limits>
#include <vector>

// For each sale day, only the cheapest earlier purchase matters.
class Solution {
  public:
    int maxProfit(std::vector<int>& prices) {
        int minimum_price = std::numeric_limits<int>::max(), best_profit = 0;
        for (int price : prices) {
            minimum_price = std::min(minimum_price, price);
            best_profit = std::max(best_profit, price - minimum_price);
        }
        return best_profit;
    }
};
