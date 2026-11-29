#include <algorithm>
#include <cstddef>
#include <functional>
#include <queue>
#include <tuple>
#include <vector>

class Solution {
  public:
    std::vector<std::vector<int>> kSmallestPairs(const std::vector<int>& nums1,
                                                 const std::vector<int>& nums2, int k) {
        std::vector<std::vector<int>> results;
        if (nums1.empty() || nums2.empty() || k <= 0) {
            return results;
        }
        using Entry = std::tuple<long long, std::size_t, std::size_t>;
        std::priority_queue<Entry, std::vector<Entry>, std::greater<Entry>> frontier;
        for (std::size_t row = 0; row < std::min(nums1.size(), static_cast<std::size_t>(k));
             ++row) {
            frontier.emplace(static_cast<long long>(nums1[row]) + nums2[0], row, 0);
        }
        while (!frontier.empty() && results.size() < static_cast<std::size_t>(k)) {
            const auto [sum, row, col] = frontier.top();
            frontier.pop();
            results.push_back({nums1[row], nums2[col]});
            if (col + 1 < nums2.size()) {
                frontier.emplace(static_cast<long long>(nums1[row]) + nums2[col + 1], row, col + 1);
            }
        }
        return results;
    }
};
