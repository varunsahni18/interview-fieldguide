#include <cstddef>
#include <stdexcept>
#include <string>

// A symbol contributes negatively exactly when the following symbol is larger.
class Solution {
  public:
    int romanToInt(const std::string& s) {
        auto value = [](char symbol) {
            switch (symbol) {
            case 'I':
                return 1;
            case 'V':
                return 5;
            case 'X':
                return 10;
            case 'L':
                return 50;
            case 'C':
                return 100;
            case 'D':
                return 500;
            case 'M':
                return 1000;
            default:
                throw std::invalid_argument("invalid Roman symbol");
            }
        };
        int total = 0;
        for (std::size_t index = 0; index < s.size(); ++index) {
            int current = value(s[index]);
            total += index + 1 < s.size() && current < value(s[index + 1]) ? -current : current;
        }
        return total;
    }
};
