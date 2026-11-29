#include <algorithm>
#include <limits>
#include <vector>

class Solution {
  public:
    int maxProfit(const std::vector<int>& prices) {
        int firstBuy = std::numeric_limits<int>::min() / 2;
        int firstSell = 0;
        int secondBuy = firstBuy;
        int secondSell = 0;
        for (int price : prices) {
            secondSell = std::max(secondSell, secondBuy + price);
            secondBuy = std::max(secondBuy, firstSell - price);
            firstSell = std::max(firstSell, firstBuy + price);
            firstBuy = std::max(firstBuy, -price);
        }
        return secondSell;
    }
};
