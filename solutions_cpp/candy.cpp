#include <cstddef>
#include <cstdint>
#include <vector>

// Count rising and falling rating runs while paying their shared peak only once.
class Solution {
  public:
    int candy(std::vector<int>& ratings) {
        if (ratings.empty())
            return 0;
        std::int64_t total = 1, rising = 0, falling = 0, peak = 0;
        for (std::size_t index = 1; index < ratings.size(); ++index) {
            if (ratings[index] > ratings[index - 1]) {
                ++rising;
                peak = rising;
                falling = 0;
                total += rising + 1;
            } else if (ratings[index] == ratings[index - 1]) {
                rising = falling = peak = 0;
                ++total;
            } else {
                rising = 0;
                ++falling;
                total += falling + 1;
                if (peak >= falling)
                    --total;
            }
        }
        return static_cast<int>(total);
    }
};
