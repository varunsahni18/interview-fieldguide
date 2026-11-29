#include <array>
#include <string>

// Track exactly how many required character occurrences are still missing.
class Solution {
  public:
    std::string minWindow(const std::string& s, const std::string& t) {
        if (t.empty() || t.size() > s.size())
            return "";
        std::array<int, 256> remaining{};
        for (unsigned char character : t)
            ++remaining[character];
        int missing = static_cast<int>(t.size());
        int left = 0;
        int best_start = 0;
        int best_length = static_cast<int>(s.size()) + 1;
        for (int right = 0; right < static_cast<int>(s.size()); ++right) {
            auto character = static_cast<unsigned char>(s[right]);
            if (remaining[character] > 0)
                --missing;
            --remaining[character];
            while (missing == 0) {
                int length = right - left + 1;
                if (length < best_length) {
                    best_start = left;
                    best_length = length;
                }
                auto outgoing = static_cast<unsigned char>(s[left++]);
                if (++remaining[outgoing] > 0)
                    ++missing;
            }
        }
        return best_length > static_cast<int>(s.size()) ? "" : s.substr(best_start, best_length);
    }
};
