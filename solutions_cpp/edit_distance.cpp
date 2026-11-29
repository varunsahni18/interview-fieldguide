#include <algorithm>
#include <cstddef>
#include <numeric>
#include <string>
#include <vector>

class Solution {
  public:
    int minDistance(const std::string& word1, const std::string& word2) {
        const auto& outer = word1.size() >= word2.size() ? word1 : word2;
        const auto& inner = word1.size() >= word2.size() ? word2 : word1;
        std::vector<int> costs(inner.size() + 1);
        std::iota(costs.begin(), costs.end(), 0);
        for (std::size_t i = 1; i <= outer.size(); ++i) {
            int diagonal = costs[0];
            costs[0] = static_cast<int>(i);
            for (std::size_t j = 1; j <= inner.size(); ++j) {
                const int above = costs[j];
                costs[j] = outer[i - 1] == inner[j - 1]
                               ? diagonal
                               : 1 + std::min({above, costs[j - 1], diagonal});
                diagonal = above;
            }
        }
        return costs.back();
    }
};
