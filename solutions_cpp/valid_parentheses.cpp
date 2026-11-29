// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <string>
#include <vector>

class Solution {
  public:
    bool isValid(const std::string& text) {
        std::vector<char> openings;
        for (char bracket : text) {
            if (bracket == '(' || bracket == '[' || bracket == '{') {
                openings.push_back(bracket);
            } else {
                char expected = bracket == ')'   ? '('
                                : bracket == ']' ? '['
                                : bracket == '}' ? '{'
                                                 : '\0';
                if (openings.empty() || openings.back() != expected)
                    return false;
                openings.pop_back();
            }
        }
        return openings.empty();
    }
};
