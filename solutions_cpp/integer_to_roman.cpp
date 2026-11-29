#include <array>
#include <stdexcept>
#include <string>
#include <utility>

// Treat subtractive spellings as ordinary descending denomination tokens.
class Solution {
  public:
    std::string intToRoman(int num) {
        if (num < 1 || num > 3999)
            throw std::invalid_argument("num must be in 1..3999");
        const std::array<std::pair<int, const char*>, 13> tokens{{{1000, "M"},
                                                                  {900, "CM"},
                                                                  {500, "D"},
                                                                  {400, "CD"},
                                                                  {100, "C"},
                                                                  {90, "XC"},
                                                                  {50, "L"},
                                                                  {40, "XL"},
                                                                  {10, "X"},
                                                                  {9, "IX"},
                                                                  {5, "V"},
                                                                  {4, "IV"},
                                                                  {1, "I"}}};
        std::string result;
        for (auto [value, token] : tokens) {
            int repetitions = num / value;
            num %= value;
            for (int count = 0; count < repetitions; ++count)
                result += token;
        }
        return result;
    }
};
