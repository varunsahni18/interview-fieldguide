#include <algorithm>
#include <cstddef>
#include <map>
#include <numeric>
#include <utility>
#include <vector>

class Solution {
  public:
    int maxPoints(const std::vector<std::vector<int>>& points) {
        int best = points.empty() ? 0 : 1;
        for (std::size_t anchor = 0; anchor < points.size(); ++anchor) {
            std::map<std::pair<long long, long long>, int> slopes;
            for (std::size_t index = anchor + 1; index < points.size(); ++index) {
                long long dx = static_cast<long long>(points[index][0]) - points[anchor][0];
                long long dy = static_cast<long long>(points[index][1]) - points[anchor][1];
                const long long divisor = std::gcd(dx, dy);
                dx /= divisor;
                dy /= divisor;
                if (dx < 0 || (dx == 0 && dy < 0)) {
                    dx = -dx;
                    dy = -dy;
                }
                best = std::max(best, ++slopes[{dy, dx}] + 1);
            }
        }
        return best;
    }
};
