#include <cstddef>
#include <string>
#include <vector>

// Word order changes while whitespace is normalized into single separators.
class Solution {
  public:
    std::string reverseWords(const std::string& s) {
        std::vector<std::string> words;
        std::size_t start = 0;
        while (start < s.size()) {
            while (start < s.size() && s[start] == ' ')
                ++start;
            auto end = start;
            while (end < s.size() && s[end] != ' ')
                ++end;
            if (end > start)
                words.push_back(s.substr(start, end - start));
            start = end;
        }
        std::string result;
        result.reserve(s.size());
        for (auto iterator = words.rbegin(); iterator != words.rend(); ++iterator) {
            if (!result.empty())
                result += ' ';
            result += *iterator;
        }
        return result;
    }
};
