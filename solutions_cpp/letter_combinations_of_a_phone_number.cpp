#include <array>
#include <cstddef>
#include <string>
#include <utility>
#include <vector>

class Solution {
  public:
    std::vector<std::string> letterCombinations(const std::string& digits) {
        if (digits.empty())
            return {};
        static const std::array<std::string, 10> keypad{"",    "",    "abc",  "def", "ghi",
                                                        "jkl", "mno", "pqrs", "tuv", "wxyz"};
        std::vector<std::string> prefixes{std::string{}};
        for (char digit : digits) {
            std::vector<std::string> expanded;
            for (const auto& prefix : prefixes) {
                for (char letter : keypad.at(static_cast<std::size_t>(digit - '0')))
                    expanded.push_back(prefix + letter);
            }
            prefixes = std::move(expanded);
        }
        return prefixes;
    }
};
