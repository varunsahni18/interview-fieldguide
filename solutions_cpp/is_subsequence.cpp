#include <cstddef>
#include <string>

// Match each requested character at its earliest available position.
class Solution {
  public:
    bool isSubsequence(const std::string& s, const std::string& t) {
        std::size_t needed = 0;
        for (char character : t)
            if (needed < s.size() && character == s[needed])
                ++needed;
        return needed == s.size();
    }
};
