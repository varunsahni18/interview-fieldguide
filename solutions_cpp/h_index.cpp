#include <algorithm>
#include <cstddef>
#include <vector>

// Citation counts above the number of papers are equivalent for the h-index.
class Solution {
  public:
    int hIndex(std::vector<int>& citations) {
        const std::size_t count = citations.size();
        std::vector<std::size_t> frequencies(count + 1, 0);
        for (int citation : citations)
            ++frequencies[std::min(static_cast<std::size_t>(citation), count)];
        std::size_t eligible = 0;
        for (std::size_t threshold = count; threshold > 0; --threshold) {
            eligible += frequencies[threshold];
            if (eligible >= threshold)
                return static_cast<int>(threshold);
        }
        return 0;
    }
};
