#include <cstddef>
#include <string>
#include <vector>

// Reuse the pattern’s own borders to skip alignments already ruled out.
class Solution {
  public:
    int strStr(const std::string& haystack, const std::string& needle) {
        if (needle.empty())
            return 0;
        std::vector<std::size_t> lps(needle.size(), 0);
        std::size_t matched = 0;
        for (std::size_t index = 1; index < needle.size(); ++index) {
            while (matched && needle[index] != needle[matched])
                matched = lps[matched - 1];
            if (needle[index] == needle[matched])
                ++matched;
            lps[index] = matched;
        }
        matched = 0;
        for (std::size_t index = 0; index < haystack.size(); ++index) {
            while (matched && haystack[index] != needle[matched])
                matched = lps[matched - 1];
            if (haystack[index] == needle[matched])
                ++matched;
            if (matched == needle.size())
                return static_cast<int>(index + 1 - needle.size());
        }
        return -1;
    }
};
