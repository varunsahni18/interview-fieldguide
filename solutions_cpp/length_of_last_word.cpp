#include <cstddef>
#include <string>

// The last word can be measured without splitting all earlier words.
class Solution {
  public:
    int lengthOfLastWord(const std::string& s) {
        std::size_t end = s.size();
        while (end > 0 && s[end - 1] == ' ')
            --end;
        std::size_t start = end;
        while (start > 0 && s[start - 1] != ' ')
            --start;
        return static_cast<int>(end - start);
    }
};
