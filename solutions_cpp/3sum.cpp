#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <vector>

// Fix one value, then solve a sorted two-sum problem while skipping duplicate runs.
class Solution {
  public:
    std::vector<std::vector<int>> threeSum(std::vector<int>& nums) {
        auto ordered = nums;
        std::sort(ordered.begin(), ordered.end());
        std::vector<std::vector<int>> triples;
        for (std::size_t anchor = 0; anchor + 2 < ordered.size(); ++anchor) {
            if (anchor > 0 && ordered[anchor] == ordered[anchor - 1])
                continue;
            if (ordered[anchor] > 0)
                break;
            std::size_t left = anchor + 1, right = ordered.size() - 1;
            while (left < right) {
                auto total =
                    static_cast<std::int64_t>(ordered[anchor]) + ordered[left] + ordered[right];
                if (total < 0)
                    ++left;
                else if (total > 0)
                    --right;
                else {
                    triples.push_back({ordered[anchor], ordered[left], ordered[right]});
                    int low = ordered[left], high = ordered[right];
                    while (left < right && ordered[left] == low)
                        ++left;
                    while (left < right && ordered[right] == high)
                        --right;
                }
            }
        }
        return triples;
    }
};
