#include <algorithm>
#include <vector>

// After sorting by start, only the final merged interval can overlap the next one.
class Solution {
  public:
    std::vector<std::vector<int>> merge(std::vector<std::vector<int>>& intervals) {
        auto ordered = intervals;
        std::sort(ordered.begin(), ordered.end());
        std::vector<std::vector<int>> merged;
        for (const auto& interval : ordered) {
            if (merged.empty() || interval[0] > merged.back()[1])
                merged.push_back(interval);
            else
                merged.back()[1] = std::max(merged.back()[1], interval[1]);
        }
        return merged;
    }
};
