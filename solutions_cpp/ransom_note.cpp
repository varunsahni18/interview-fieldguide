#include <array>
#include <string>

// The magazine is a consumable multiset, not a set of available letters.
class Solution {
  public:
    bool canConstruct(const std::string& ransomNote, const std::string& magazine) {
        std::array<int, 26> available{};
        for (char character : magazine)
            ++available[character - 'a'];
        for (char character : ransomNote)
            if (--available[character - 'a'] < 0)
                return false;
        return true;
    }
};
