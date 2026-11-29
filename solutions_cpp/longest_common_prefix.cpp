#include <cstddef>
#include <string>
#include <vector>

// A common prefix ends at the first missing or mismatched column.
class Solution {
  public:
    std::string longestCommonPrefix(std::vector<std::string>& strs) {
        if (strs.empty())
            return {};
        for (std::size_t index = 0; index < strs[0].size(); ++index) {
            for (std::size_t word = 1; word < strs.size(); ++word) {
                if (index >= strs[word].size() || strs[word][index] != strs[0][index])
                    return strs[0].substr(0, index);
            }
        }
        return strs[0];
    }
};
