#include <cctype>
#include <cstddef>
#include <string>

// Ignore irrelevant characters while comparing both ends in constant space.
class Solution {
  public:
    bool isPalindrome(const std::string& s) {
        std::size_t left = 0, right = s.size();
        auto significant = [](char c) { return std::isalnum(static_cast<unsigned char>(c)) != 0; };
        auto lowered = [](char c) { return std::tolower(static_cast<unsigned char>(c)); };
        while (left < right) {
            while (left < right && !significant(s[left]))
                ++left;
            while (left < right && !significant(s[right - 1]))
                --right;
            if (left == right)
                break;
            if (lowered(s[left]) != lowered(s[right - 1]))
                return false;
            ++left;
            --right;
        }
        return true;
    }
};
