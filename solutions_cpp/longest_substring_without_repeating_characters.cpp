#include <algorithm>
#include <array>
#include <string>

// Jump the left boundary directly past the last conflicting character.
class Solution {
  public:
    int lengthOfLongestSubstring(const std::string& s) {
        std::array<int, 256> last_seen;
        last_seen.fill(-1);
        int left = 0;
        int best_length = 0;
        for (int right = 0; right < static_cast<int>(s.size()); ++right) {
            unsigned char character = static_cast<unsigned char>(s[right]);
            left = std::max(left, last_seen[character] + 1);
            last_seen[character] = right;
            best_length = std::max(best_length, right - left + 1);
        }
        return best_length;
    }
};
