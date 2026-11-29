#include <algorithm>
#include <cstddef>
#include <vector>

// Existing sorted disjoint intervals let insertion avoid a full sort.
class Solution {
  public:
    std::vector<std::vector<int>> insert(std::vector<std::vector<int>>& intervals,
                                         std::vector<int>& newInterval) {
        std::vector<std::vector<int>> result;
        std::size_t index = 0;
        int new_start = newInterval[0], new_end = newInterval[1];
        while (index < intervals.size() && intervals[index][1] < new_start)
            result.push_back(intervals[index++]);
        while (index < intervals.size() && intervals[index][0] <= new_end) {
            new_start = std::min(new_start, intervals[index][0]);
            new_end = std::max(new_end, intervals[index][1]);
            ++index;
        }
        result.push_back({new_start, new_end});
        while (index < intervals.size())
            result.push_back(intervals[index++]);
        return result;
    }
};
