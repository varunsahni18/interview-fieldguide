// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <optional>
#include <vector>

class Solution {
  public:
    int findMinArrowShots(std::vector<std::vector<int>>& points) {
        auto ordered = points;
        std::sort(ordered.begin(), ordered.end(),
                  [](const auto& first, const auto& second) { return first[1] < second[1]; });
        int arrows = 0;
        std::optional<int> position;
        for (const auto& interval : ordered) {
            if (!position || interval[0] > *position) {
                ++arrows;
                position = interval[1];
            }
        }
        return arrows;
    }
};
