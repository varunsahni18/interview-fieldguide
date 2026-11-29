#include <cstddef>
#include <string>
#include <vector>

class Solution {
  public:
    bool isInterleave(const std::string& first, const std::string& second,
                      const std::string& target) {

        const std::string& outer = first.size() >= second.size() ? first : second;
        const std::string& inner = first.size() >= second.size() ? second : first;
        if (outer.size() + inner.size() != target.size()) {
            return 0;
        }
        std::vector<unsigned char> possible(inner.size() + 1, 0);
        possible[0] = 1;
        for (std::size_t i = 0; i <= outer.size(); ++i) {
            for (std::size_t j = 0; j <= inner.size(); ++j) {
                if (i == 0 && j == 0) {
                    continue;
                }
                const char character = target[i + j - 1];
                const auto above = i > 0 && (character == outer[i - 1]) ? possible[j] : 0;
                const auto left = j > 0 && (character == inner[j - 1]) ? possible[j - 1] : 0;
                possible[j] = above || left;
            }
        }
        return possible.back();
    }
};
