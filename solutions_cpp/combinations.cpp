#include <functional>
#include <vector>

class Solution {
  public:
    std::vector<std::vector<int>> combine(int n, int k) {
        std::vector<std::vector<int>> result;
        std::vector<int> path;
        std::function<void(int)> visit = [&](int start) {
            const int remaining = k - static_cast<int>(path.size());
            if (remaining == 0) {
                result.push_back(path);
                return;
            }
            for (int value = start; value <= n - remaining + 1; ++value) {
                path.push_back(value);
                visit(value + 1);
                path.pop_back();
            }
        };
        if (k >= 0 && k <= n)
            visit(1);
        return result;
    }
};
