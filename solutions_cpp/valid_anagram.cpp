#include <algorithm>
#include <array>
#include <cstddef>
#include <string>

// Anagrams have equal multiplicity for every character.
class Solution {
  public:
    bool isAnagram(const std::string& s, const std::string& t) {
        if (s.size() != t.size())
            return false;
        std::array<int, 26> balances{};
        for (std::size_t index = 0; index < s.size(); ++index) {
            ++balances[s[index] - 'a'];
            --balances[t[index] - 'a'];
        }
        return std::all_of(balances.begin(), balances.end(),
                           [](int balance) { return balance == 0; });
    }
};
